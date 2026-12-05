# AWS EventBridge Scheduler Configuration

## 1. Overview

Amazon EventBridge Scheduler automates the daily execution of the AWS Glue Python Shell extraction job. The schedule initiates data extraction from PostgreSQL after the daily source database refresh.

This component eliminates the need for manual extraction and supports the automated Sales Analytics Pipeline.

## 2. Schedule Configuration

| Parameter | Configuration |
|---|---|
| Schedule name | sales-analytics-daily-pipeline |
| AWS Region | us-east-1 |
| Schedule group | default |
| Schedule type | Recurring |
| Frequency | Daily |
| Cron expression | cron(0 8 * * ? *) |
| Execution time zone | America/New_York |
| Eastern Time | 8:00 AM |
| Central Time | 7:00 AM |
| Flexible time window | Off |
| Schedule status | Enabled |
| Action after completion | NONE |
| Retry policy | Disabled |
| Dead-letter queue | Not configured |

## 3. Target Configuration

| Parameter | Configuration |
|---|---|
| Target service | AWS Glue |
| API operation | StartJobRun |
| Glue job name | DEA-Sales-Analytics-Raw-Extraction |
| Execution role | DEA-Sales-Analytics-Scheduler-Role |

### Target Input

```json
{
  "JobName": "DEA-Sales-Analytics-Raw-Extraction"
}
```

## 4. IAM Security

The EventBridge Scheduler uses a dedicated IAM execution role.

The role allows the scheduler to invoke the AWS Glue extraction job using the following permission:

```json
{
  "Effect": "Allow",
  "Action": "glue:StartJobRun",
  "Resource": "arn:aws:glue:us-east-1:YOUR_ACCOUNT_ID:job/DEA-Sales-Analytics-Raw-Extraction"
}
```

The trusted service principal is:

```json
{
  "Service": "scheduler.amazonaws.com"
}
```

The AWS account identifier has been replaced with a placeholder for security.

## 5. Daily Execution Workflow

```mermaid
flowchart TD
    A[PostgreSQL Refresh - 7:30 AM ET]
    --> B[EventBridge Scheduler - 8:00 AM ET]
    B --> C[AWS Glue Python Shell]
    C --> D[PostgreSQL Data Extraction]
    D --> E[Amazon S3 Landing Zone]
    E --> F[Extraction Manifest and Completion Marker]
    F -. Expected batch readiness .-> G[Snowflake Task - 9:15 AM ET]
    G --> H[Bronze Layer]
    H --> I[Silver Layer]
    I --> J[Gold Layer]
    J --> K[Streamlit Dashboard]
    C --> L[CloudWatch Logs]
    G --> M[Pipeline Execution Log]
```

Snowflake operates on an independent schedule. The 75-minute interval between AWS Glue and Snowflake provides time for data extraction.

## 6. Monitoring and Validation

Daily execution is monitored using:

- AWS Glue job run history.
- Amazon CloudWatch execution logs.
- Amazon S3 extraction manifests.
- Extraction completion markers.
- Snowflake task history.
- Snowflake pipeline execution logs.
- Streamlit dashboard verification.

## 7. Seven-Day Validation

The planned validation period is December 5–11, 2026.

Successful daily executions will be documented using actual execution evidence.

## 8. Known Operational Limitations

- Snowflake and EventBridge use independent schedules.
- Automatic completion-marker enforcement in Snowflake has not been verified.
- Repeated full-snapshot extraction and downstream duplicate handling require operational validation.
- Automated retries and a dead-letter queue are not configured.

## 9. Implementation Status

- EventBridge schedule created: Completed.
- IAM execution role configured: Completed.
- AWS Glue target configured: Completed.
- Daily schedule enabled: Completed.
- Seven-day end-to-end validation: Pending verification.
