
import sys
import json
import boto3
import psycopg2

from datetime import datetime, timezone
from uuid import uuid4
from psycopg2 import sql
from awsglue.utils import getResolvedOptions


# Step 1: Retrieve job parameters

args = getResolvedOptions(
    sys.argv,
    ["SECRET_NAME"]
)

secret_name = args["SECRET_NAME"]
region_name = "us-east-1"

bucket_name = "your-s3-bucket-name"

batch_size = 1000
max_file_bytes = 16 * 1024 * 1024


# Step 2: Initialize AWS clients

secrets_client = boto3.client(
    "secretsmanager",
    region_name=region_name
)

s3_client = boto3.client(
    "s3",
    region_name=region_name
)


# Step 3: Retrieve PostgreSQL credentials

response = secrets_client.get_secret_value(
    SecretId=secret_name
)

secret = json.loads(response["SecretString"])

print("Database credentials retrieved successfully.")


# Step 4: Connect to PostgreSQL

connection = psycopg2.connect(
    host=secret["host"],
    database=secret["dbname"],
    user=secret["username"],
    password=secret["password"],
    port=secret.get("port", 5432),
    sslmode="require",
    connect_timeout=15
)


# Step 5: Define verified source tables

source_tables = [
    "leads_raw",
    "lead_activites_raw",
    "close_crm_users_raw",
    "custom_activites_raw"
]


# Step 6: Generate extraction date and batch ID

extraction_time = datetime.now(timezone.utc)

extraction_date = extraction_time.strftime(
    "%Y-%m-%d"
)

batch_id = (
    extraction_time.strftime("%Y%m%dT%H%M%S")
    + "_" + uuid4().hex[:8]
)

total_records = 0

manifest = {
    "batch_id": batch_id,
    "extraction_date": extraction_date,
    "started_at": extraction_time.isoformat(),
    "extraction_type": "full",
    "status": "IN_PROGRESS",
    "tables": {}
}


# Helper function: Upload objects to S3

def upload_to_s3(key, body, content_type):

    s3_client.put_object(
        Bucket=bucket_name,
        Key=key,
        Body=body,
        ContentType=content_type,
        ServerSideEncryption="AES256"
    )


# Step 7: Extract full source data

try:

    connection.set_session(
        readonly=True,
        isolation_level="REPEATABLE READ"
    )

    print("PostgreSQL connection successful.")

    for table_name in source_tables:

        print(f"Extracting table: {table_name}")

        table_records = 0
        part_number = 0
        uploaded_files = []

        # Server-side cursor for memory management

        with connection.cursor(
            name=f"cursor_{table_name}"
        ) as cursor:

            query = sql.SQL("""
                SELECT raw_data::text, insert_date
                FROM {}.{}
            """).format(
                sql.Identifier("raw"),
                sql.Identifier(table_name)
            )

            cursor.execute(query)

            records = []
            file_bytes = 0

            def flush_records():

                global part_number, table_records
                global file_bytes

                if not records:
                    return

                part_number += 1

                s3_key = (
                    f"raw/"
                    f"date={extraction_date}/"
                    f"source={table_name}/"
                    f"batch={batch_id}/"
                    f"part_{part_number:05d}.ndjson"
                )

                ndjson_data = b"".join(records)

                upload_to_s3(
                    s3_key,
                    ndjson_data,
                    "application/x-ndjson"
                )

                uploaded_files.append({
                    "key": s3_key,
                    "records": len(records),
                    "bytes": len(ndjson_data)
                })

                table_records += len(records)

                print(
                    f"{table_name}: "
                    f"Part {part_number} uploaded. "
                    f"Records: {len(records)}"
                )

                records.clear()
                file_bytes = 0


            # Step 8: Process records in chunks

            while True:

                rows = cursor.fetchmany(batch_size)

                if not rows:
                    break

                for raw_data, insert_date in rows:

                    record = {
                        "raw_data": json.loads(raw_data)
                        if raw_data is not None else None,

                        "insert_date": insert_date.isoformat()
                        if insert_date is not None else None
                    }

                    encoded_record = (
                        json.dumps(
                            record,
                            ensure_ascii=False
                        ) + "\n"
                    ).encode("utf-8")

                    if records and (
                        file_bytes + len(encoded_record)
                        > max_file_bytes
                        or len(records) >= batch_size
                    ):
                        flush_records()

                    records.append(encoded_record)
                    file_bytes += len(encoded_record)

            # Upload remaining records

            flush_records()


        # Step 9: Record table extraction results

        manifest["tables"][table_name] = {
            "records": table_records,
            "files": part_number,
            "objects": uploaded_files
        }

        total_records += table_records

        print(
            f"Completed {table_name}: "
            f"{table_records} records."
        )


    # Step 10: Create successful batch manifest

    manifest["status"] = "SUCCESS"
    manifest["total_records"] = total_records

    manifest["completed_at"] = (
        datetime.now(timezone.utc).isoformat()
    )

    control_prefix = (
        f"raw/"
        f"date={extraction_date}/"
        f"batch={batch_id}/"
    )

    manifest_key = (
        control_prefix + "manifest.json"
    )

    upload_to_s3(
        manifest_key,
        json.dumps(
            manifest,
            indent=4
        ).encode("utf-8"),
        "application/json"
    )


    # Step 11: Create completion marker

    success_key = (
        control_prefix + "_SUCCESS"
    )

    upload_to_s3(
        success_key,
        b"",
        "application/octet-stream"
    )


    # Step 12: Display extraction summary

    print("--------------------------------")
    print("Full extraction completed successfully.")
    print(f"Batch ID: {batch_id}")
    print(f"Total records extracted: {total_records}")
    print(f"Manifest: {manifest_key}")
    print("--------------------------------")


except Exception as error:

    print(f"Extraction failed: {error}")

    raise


finally:

    connection.close()

    print("PostgreSQL connection closed.")
