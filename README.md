# Sales Analytics Pipeline

## 1. Project Overview

This project implements an end-to-end automated data engineering pipeline designed to transform raw Customer Relationship Management (CRM) data into actionable sales performance insights.

The solution integrates PostgreSQL, AWS cloud services, Snowflake Medallion Architecture, and Amazon QuickSight to support centralized data processing, automated pipeline execution, interactive reporting, and business intelligence.

Microsoft Power BI Desktop and Streamlit were also explored during earlier reporting implementation phases. Amazon QuickSight serves as the final business intelligence reporting solution.

## 2. Business Objectives

- Automate daily sales data extraction and processing.
- Centralize CRM data within a cloud data warehouse.
- Improve data quality through cleaning, transformation, and deduplication.
- Provide actionable insights into sales team performance.
- Monitor appointment bookings, attendance, conversions, and sales.
- Track sales revenue and cash collection.
- Reduce manual reporting and data processing efforts.
- Support interactive business intelligence reporting.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| PostgreSQL | Source CRM database |
| Python | Data extraction and processing |
| AWS Glue | Automated data extraction jobs |
| Amazon S3 | Raw data landing and storage |
| AWS Secrets Manager | Secure credential management |
| AWS IAM | Access and permission management |
| Amazon EventBridge | Daily extraction scheduling |
| Amazon CloudWatch | AWS execution monitoring |
| Snowflake | Cloud data warehouse |
| SQL | Data transformation and analytics |
| Snowflake Tasks | Automated warehouse processing |
| Snowflake Stored Procedures | Pipeline processing and orchestration |
| RSA Key-Pair Authentication | Secure Snowflake connectivity |
| Amazon QuickSight | Final interactive BI reporting |
| Microsoft Power BI Desktop | Earlier reporting implementation |
| Streamlit | Earlier reporting application |
| Draw.io | Architecture and ERD documentation |
| GitHub | Version control and project documentation |

## 4. System Architecture

The architecture illustrates the complete data flow from PostgreSQL through AWS and Snowflake to Amazon QuickSight.

![Final System Architecture](architecture/Sales_Analytics_Final_Architecture.drawio.png)

### 4.1 Data Flow

PostgreSQL → AWS Glue → Amazon S3 → Snowflake Bronze → Snowflake Silver → Snowflake Gold → Amazon QuickSight

### 4.2 Medallion Architecture

| Layer | Responsibility |
|---|---|
| Bronze | Raw data ingestion and preservation |
| Silver | JSON processing, data cleaning, deduplication, and transformation |
| Gold | Business reporting, analytical views, and KPI calculations |

## 5. Entity Relationship Diagrams (ERD)

### 5.1 Source and Bronze Layer

![Source and Bronze](architecture/ERD-01_Source_Bronze.drawio.png)

### 5.2 Silver Layer

![Silver Layer](architecture/ERD-02_Silver.drawio.png)

### 5.3 Gold Reporting Layer

![Gold Reporting](architecture/ERD-03_Gold_Reporting.drawio.png)

### 5.4 Amazon QuickSight Reporting Layer

![QuickSight Reporting](architecture/ERD-04_QuickSight.drawio.png)

[View Architecture Documentation](architecture/README.md)

## 6. Data Extraction and Ingestion

AWS Glue extracts CRM data from PostgreSQL and stores raw data in Amazon S3.

The source data includes:

- Lead activities
- Custom activities
- Close CRM users
- Lead information

Snowflake storage integrations, external stages, file formats, and COPY INTO operations support ingestion into the Bronze layer.

## 7. Data Transformation

The Snowflake transformation process includes:

- JSON parsing and repair
- Nested JSON extraction
- Data type standardization
- Duplicate record identification
- Latest-record selection
- Incremental data processing
- MD5-based change detection
- MERGE operations
- Data quality checks
- Business reporting transformations

## 8. Automated Pipeline Orchestration

Amazon EventBridge, AWS Glue, Snowflake Tasks, and stored procedures support scheduled pipeline execution.

The automated workflow includes:

1. Scheduled PostgreSQL data extraction.
2. Raw data delivery to Amazon S3.
3. Snowflake Bronze ingestion.
4. Silver layer transformation.
5. Gold reporting layer processing.
6. Pipeline execution monitoring.
7. Data quality and validation checks.

Snowflake is used for warehouse orchestration without requiring Apache Airflow.

## 9. Business Intelligence Reporting

Amazon QuickSight connects to Snowflake Gold reporting views through a secured data source.

Four business intelligence dashboards were developed and published.

### 9.1 Outbound Setter Dashboard

Tracks outbound calling activity, prospects contacted, strategy calls, sales, and cash collected.

![Outbound Setter Dashboard](quicksight/01_outbound_setter_dashboard.png)

### 9.2 Inbound Setter Dashboard

Tracks inbound leads, bookings, strategy calls, sales conversions, and cash collected.

![Inbound Setter Dashboard](quicksight/02_inbound_setter_dashboard.png)

### 9.3 Closer Dashboard

Tracks monthly closer performance, booked calls, attendance, cancellations, sales, and cash collected.

![Closer Dashboard](quicksight/03_closer_dashboard.png)

### 9.4 Objections Faced Dashboard

Provides insights into sales objections and objection category distributions.

![Objections Faced Dashboard](quicksight/04_objections_faced_dashboard.png)

### 9.5 Dashboard Features

- Interactive date filters
- Categorical filters
- KPI cards
- Detailed reporting tables
- Performance comparison charts
- Sales activity trends
- SPICE datasets
- Published dashboards

[View QuickSight Dashboard Documentation](quicksight/README.md)

## 10. Security and Access Management

The project incorporates security controls including:

- AWS IAM roles and permissions
- AWS Secrets Manager
- Snowflake storage integrations
- RSA key-pair authentication
- Snowflake reporting roles
- Read-only reporting permissions
- Controlled QuickSight dataset access

Credentials, private keys, passwords, and confidential source data must not be stored in the public repository.

## 11. Pipeline Validation

The automated pipeline was monitored over seven consecutive days.

| Validation Metric | Result |
|---|---|
| Start Date | December 5, 2026 |
| End Date | December 11, 2026 |
| Validation Duration | 7 consecutive days |
| Execution Method | Automated scheduling |
| Recorded Execution Success Rate | 100% |
| Historical Execution Validation | Passed |

Validation activities included:

- AWS Glue execution monitoring
- Snowflake execution history
- S3 extraction manifests
- Bronze data quality checks
- Silver table validation
- Gold duplicate checks
- Reporting view validation

[View Pipeline Validation Evidence](validation/README.md)

## 12. SME-Guided Business Report Validation

The four business reporting models were reviewed using project requirements, SME-provided SQL references, and sample reporting outputs.

Validation activities included:

- Reviewing business reporting definitions
- Comparing report structures
- Reviewing KPI calculation logic
- Correcting Gold reporting views
- Validating QuickSight datasets and dashboards
- Investigating reporting discrepancies

Following SME guidance, the implementation focuses on required business reporting fields rather than additional columns contained in reference CSV files.

Exact numerical parity with every SME reference output has not been established.

Some historical CRM user payloads remain unresolved due to malformed serialization. These limitations should be considered when interpreting affected reporting results.

The seven-day execution success rate represents pipeline execution history and does not imply complete data reconciliation.

## 13. Repository Structure

    sales-analytics-pipeline/
    |
    |-- AWS/
    |-- architecture/
    |   |-- README.md
    |   |-- Sales_Analytics_Final_Architecture.drawio.png
    |   |-- ERD-01_Source_Bronze.drawio.png
    |   |-- ERD-02_Silver.drawio.png
    |   |-- ERD-03_Gold_Reporting.drawio.png
    |   |-- ERD-04_QuickSight.drawio.png
    |
    |-- documentation/
    |-- powerbi/
    |-- quicksight/
    |   |-- README.md
    |   |-- 01_outbound_setter_dashboard.png
    |   |-- 02_inbound_setter_dashboard.png
    |   |-- 03_closer_dashboard.png
    |   |-- 04_objections_faced_dashboard.png
    |
    |-- snowflake/
    |   |-- automation/
    |   |-- bronze/
    |   |-- silver/
    |   |-- gold/
    |   |-- security/
    |
    |-- streamlit/
    |-- validation/
    |-- .gitignore
    |-- README.md

## 14. Project Deliverables

- PostgreSQL source data analysis
- AWS automated data extraction
- Amazon S3 data landing zone
- Snowflake Medallion Architecture
- Bronze, Silver, and Gold data processing
- Incremental processing and deduplication
- Automated pipeline orchestration
- Seven-day execution validation evidence
- Four business reporting models
- SME-guided report validation
- Secure Snowflake and QuickSight connectivity
- Four published QuickSight dashboards
- Updated system architecture
- Four ERD diagrams
- GitHub project documentation

## 15. Skills Demonstrated

- End-to-end data engineering
- Cloud data architecture
- ETL and ELT development
- Python programming
- Advanced SQL
- JSON data processing
- Data modeling
- Data warehouse development
- Incremental data loading
- Workflow automation
- Data quality management
- Cloud security
- Business intelligence
- KPI reporting
- Technical documentation
- Version control

## 16. Project Conclusion

The Sales Analytics Pipeline demonstrates an end-to-end cloud data engineering implementation that transforms raw CRM data into structured business intelligence reports.

The solution combines AWS data extraction, Amazon S3 storage, Snowflake Medallion Architecture, automated orchestration, and Amazon QuickSight dashboards.

The project demonstrates practical experience in designing, implementing, automating, monitoring, and documenting a cloud-based analytical data platform.

## 17. Author

**Myriam Lucile**

Data Engineering Portfolio Project

Technologies: Python | SQL | AWS | Snowflake | Amazon QuickSight | GitHub
