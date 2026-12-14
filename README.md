# Sales Analytics Pipeline

## 1. Project Overview

This project implements an end-to-end automated data engineering pipeline designed to transform raw Customer Relationship Management (CRM) data into actionable sales performance insights.

The solution integrates PostgreSQL, AWS cloud services, Snowflake Medallion Architecture, Microsoft Power BI Desktop, and Streamlit to support centralized data processing, automated pipeline execution, interactive reporting, and business intelligence.

## 2. Business Objectives

- Automate daily sales data extraction and processing.
- Centralize CRM data within a cloud data warehouse.
- Improve data quality through cleaning, transformation, and deduplication.
- Provide actionable insights into sales team performance.
- Monitor appointment bookings, attendance, conversions, and sales.
- Reduce manual reporting and data processing efforts.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| PostgreSQL | Source database |
| Python | Data extraction and processing |
| AWS Glue | Automated extraction jobs |
| Amazon S3 | Raw data landing zone |
| AWS Secrets Manager | Secure credential management |
| AWS IAM | Access management |
| Amazon EventBridge | Daily extraction scheduling |
| Amazon CloudWatch | AWS execution monitoring |
| Snowflake | Cloud data warehouse |
| SQL | Data transformation and analytics |
| Snowflake Tasks | Scheduled warehouse processing |
| Microsoft Power BI Desktop | Interactive business intelligence reporting and sales performance visualization |
| GitHub | Version control and project documentation |

## 4. System Architecture

The following Draw.io architecture diagram illustrates the end-to-end system design of the Sales Analytics Pipeline.

<img width="1173" height="951" alt="image" src="https://github.com/user-attachments/assets/62a96380-a49f-46b4-90b2-daaed66cffc3" />


The architecture separates data extraction, cloud storage, data transformation, workflow orchestration, data quality management, and business intelligence reporting into distinct components.


The architecture separates data extraction, storage, transformation, orchestration, and visualization into distinct components.

### 4.1 Entity Relationship Diagram (ERD)

The Entity Relationship Diagram illustrates the logical data model, key entities, and relationships supporting the Sales Analytics Pipeline across the data warehouse.

The data model supports CRM activity processing, user mapping, lead enrichment, and business performance reporting.
<img width="1193" height="1057" alt="image" src="https://github.com/user-attachments/assets/a2016541-72e6-4373-b932-53cc9f928a39" />
<img width="789" height="1159" alt="image" src="https://github.com/user-attachments/assets/2b2ac141-d2e5-47d6-a647-bad1355a3e6c" />
<img width="746" height="1155" alt="image" src="https://github.com/user-attachments/assets/73d13f02-7203-4782-8211-622465f92f41" />

## 5. Medallion Architecture

### Bronze Layer — Raw Data

The Bronze layer stores raw CRM records extracted from PostgreSQL and delivered through Amazon S3.

Source entities include:

- Lead activities
- Custom activities
- CRM users
- Leads

Raw JSON records are stored using Snowflake VARIANT columns alongside ingestion timestamps.

### Silver Layer — Cleaned and Transformed Data

The Silver layer processes raw data into structured analytical datasets.

Transformation operations include:

- Malformed JSON repair
- JSON parsing and flattening
- Data type conversion
- MD5 hash generation
- CRM user mapping
- Custom activity mapping
- Email activity processing
- Lead activity enrichment

### Gold Layer — Business Analytics

The Gold layer provides business-ready analytical views supporting sales performance reporting.

Historical activity deduplication and business logic are applied to support reporting and performance analysis.

## 6. Business Intelligence Dashboard

The Streamlit application provides four analytical reports.

### Inbound Setter Daily Report
<img width="892" height="1186" alt="image" src="https://github.com/user-attachments/assets/74c2f7fc-faa9-45ce-9f82-81294bbcaaec" />

Tracks inbound appointments, attendance, strategy call bookings, conversions, and sales performance.

### Outbound Setter Daily Report
<img width="861" height="1200" alt="image" src="https://github.com/user-attachments/assets/5a58969b-4720-48bc-8782-9a5062b70b1c" />

Tracks outbound prospecting, dialing activities, appointments, attendance, conversions, and sales performance.

### Closer Monthly Report
<img width="865" height="1141" alt="image" src="https://github.com/user-attachments/assets/75b9a744-4514-4cd3-8d8f-ce458f302644" />

Provides monthly insights into closer performance and sales outcomes.

### Objections Faced Daily Report
<img width="854" height="1129" alt="image" src="https://github.com/user-attachments/assets/23762d38-455c-4569-9acb-fff983430e5b" />

Supports the analysis of sales objections encountered during customer interactions.

## 7. Pipeline Automation

The pipeline is configured for scheduled daily execution.

| Process | Eastern Time | Central Time |
|---|---|---|
| Source database refresh | 7:30 AM | 6:30 AM |
| AWS Glue extraction | 8:00 AM | 7:00 AM |
| Snowflake processing | 9:15 AM | 8:15 AM |

AWS Glue generates extraction manifests and completion markers in Amazon S3.

Snowflake scheduled tasks coordinate warehouse processing through stored procedures. Pipeline execution logs capture processing status, batch identifiers, timestamps, and error messages.

## 8. Data Quality and Validation

The project incorporates data quality and monitoring mechanisms, including:

- Extraction manifest inspection
- Historical record count reconciliation
- JSON validation and repair
- MD5 hash generation
- Activity deduplication
- Transformation validation
- Pipeline execution logging
- Dashboard verification

The automated pipeline is undergoing seven-day operational validation.

## 9. Repository Structure
```text
sales-analytics-pipeline/
│
├── AWS/
│
├── architecture/
│
├── documentation/
│
├── powerbi/
│   └── README.md
│
├── snowflake/
│   ├── automation/
│   │   └── 15_automate_daily_pipeline.sql
│   │
│   ├── bronze/
│   │   ├── 01_create_database_schemas.sql
│   │   ├── 02_create_bronze_tables.sql
│   │   ├── 03_create_storage_integration.sql
│   │   ├── 04_create_file_format_stage.sql
│   │   ├── 05_inspect_staged_data.sql
│   │   ├── 06_load_bronze_tables.sql
│   │   ├── 07_validate_bronze_tables.sql
│   │   ├── 08_inspect_bronze_json.sql
│   │   └── 12_load_full_historical_data.sql
│   │
│   ├── gold/
│   │   └── 14_create_gold_views.sql
│   │
│   └── silver/
│       ├── 09_create_json_repair_udf.sql
│       ├── 10_create_silver_tables.sql
│       ├── 11_populate_silver_tables.sql
│       └── 13_process_historical_silver.sql
│
├── streamlit/
│   └── streamlit_app.py
│
├── validation/
│   └── README.md
│
├── .gitignore
└── README.md
```

### Repository Navigation

- [AWS](AWS/) — Automated data extraction and scheduling.
- [Architecture](architecture/) — System architecture and design.
- [Documentation](documentation/) — Technical documentation and source-to-target mapping.
- [Snowflake](snowflake/) — Bronze, Silver, Gold, and automation SQL scripts.
- [Power BI](powerbi/) — Business intelligence dashboard documentation and screenshots.
- [Streamlit](streamlit/) — Interactive sales analytics application.
- [Validation](validation/) — Seven-day automated pipeline validation documentation.


## 10. Security and Access Management

The project uses AWS Secrets Manager, IAM roles, and Snowflake storage integration to support secure access to cloud resources.

Database passwords, access keys, confidential CRM records, and personally identifiable information are excluded from this repository.

## 11. Seven-Day Pipeline Validation

Planned validation period: December 5–11, 2026.

| Day | Date | Validation Status |
|---|---|---|
| Day 1 | December 5, 2026 | Pending |
| Day 2 | December 6, 2026 | Pending |
| Day 3 | December 7, 2026 | Pending |
| Day 4 | December 8, 2026 | Pending |
| Day 5 | December 9, 2026 | Pending |
| Day 6 | December 10, 2026 | Pending |
| Day 7 | December 11, 2026 | Pending |

Execution evidence and validation results will be added as scheduled runs are completed and verified.

## 12. Skills Demonstrated

- End-to-end data pipeline development
- Cloud data engineering
- Python programming
- SQL development
- ETL and ELT workflows
- Data warehouse architecture
- Medallion Architecture
- Data modeling
- JSON processing
- Data quality management
- Workflow orchestration
- Business intelligence
- Technical documentation
- Version control

## 13. Project Status
## Final Seven-Day Automated Pipeline Validation

The Sales Analytics Pipeline successfully completed seven consecutive days of automated execution from December 5 through December 11, 2026.

### Execution Summary

| Validation Metric | Result |
|---|---:|
| Expected execution days | 7 |
| Actual execution days | 7 |
| Successful AWS Glue executions | 7 |
| Successful Snowflake executions | 7 |
| Failed executions during validation | 0 |
| AWS Glue retries | 0 |
| Successful extraction manifests | 7 |
| S3 completion markers | 7 |
| Matched extraction and processing batches | 7 |
| Execution success rate | 100% |

### Daily Execution Results

| Date | Extracted Records | Bronze | Silver | Gold | Overall |
|---|---:|---|---|---|---|
| 2026-12-05 | 588,380 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-06 | 591,572 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-07 | 605,168 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-08 | 618,584 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-09 | 617,571 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-10 | 628,674 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |
| 2026-12-11 | 637,394 | SUCCESS | SUCCESS | VIEWS_READY | SUCCESS |

Extracted record counts represent daily full snapshots and may contain recurring historical records.

### Data Quality Validation

- Zero SQL NULL payloads across the four Bronze source tables.
- Zero missing Bronze insertion dates.
- Zero missing activity IDs in the Silver activity summary.
- Zero missing lead IDs in the Silver activity summary.
- Zero missing activity dates in the Silver activity summary.
- Zero duplicate lead ID and activity ID combinations in the Gold deduplicated activity view.
- All 14 Gold views available.
- Successful batch-level reconciliation between extraction manifests and pipeline execution logs.

### Business Intelligence and Reporting

Streamlit was initially implemented as the interactive reporting solution. Following SME recommendations, Microsoft Power BI was subsequently implemented as the business intelligence reporting tool.

The reporting solution supports four business reporting models:

- Inbound Setter Daily Performance
- Outbound Setter Daily Performance
- Closer Monthly Performance
- Objections Faced Daily Analysis

### Known Limitations and Follow-Up Items

- Automatic stage-file cleanup remains outstanding. The final inspection identified 9,064 retained NDJSON files from the seven-day validation period.
- Batch execution reconciliation passed; exact per-batch source-to-target record-count reconciliation has not been fully verified.
- Daily full snapshots increase storage volume and processing time. Incremental processing and retention optimization remain areas for improvement.
- Final business acceptance and SME feedback are pending.

### Validation Evidence

Detailed execution results, data quality checks, and supporting screenshots are available in the [validation directory](./validation/).

## Final Project Status

**Implementation:** Completed for the core pipeline and reporting solution.

**Seven-day automated execution validation:** PASSED — 100% success rate.

**Project submission status:** Ready for SME review and feedback, with outstanding limitations documented.

The project demonstrates end-to-end data extraction, cloud orchestration, Snowflake Medallion Architecture, SQL transformation, data quality validation, deduplication, business intelligence reporting, and automated pipeline monitoring.

## 14. Author

**Myriam**

Data Engineering Student — Data Engineer Academy

This project demonstrates the practical implementation of cloud-based data engineering, automated data processing, and business intelligence reporting.
