# Sales Analytics Pipeline — Architecture

## 1. Overview

This directory contains the updated system architecture and Entity Relationship Diagrams (ERD) for the Sales Analytics Pipeline.

The architecture integrates PostgreSQL, AWS Glue, Amazon S3, Snowflake Medallion Architecture, automated orchestration, and AWS QuickSight reporting.

## 2. Final System Architecture

![Final System Architecture](Sales_Analytics_Final_Architecture.drawio.png)

## 3. Entity Relationship Diagrams (ERD)

### 3.1 Source and Bronze Layer

![Source and Bronze Layer](ERD-01_Source_Bronze.drawio.png)

### 3.2 Silver Layer

![Silver Layer](ERD-02_Silver.drawio.png)

### 3.3 Gold Reporting Layer

![Gold Reporting Layer](ERD-03_Gold_Reporting.drawio.png)

### 3.4 AWS QuickSight Reporting Layer

![QuickSight Reporting Layer](ERD-04_QuickSight.drawio.png)

## 4. Architecture Components

| Component | Purpose |
|---|---|
| PostgreSQL | Source CRM database |
| AWS Glue | Automated data extraction |
| Amazon S3 | Raw data landing and storage |
| Snowflake Bronze | Raw data ingestion |
| Snowflake Silver | Cleaning, transformation and deduplication |
| Snowflake Gold | Business reporting and KPI calculations |
| Amazon EventBridge | Automated extraction scheduling |
| Snowflake Tasks | Automated warehouse processing |
| AWS QuickSight | Interactive business intelligence dashboards |

## 5. Business Reporting

The Gold reporting layer supports four business reports:

- Outbound Setter — Daily
- Inbound Setter — Daily
- Closer — Monthly
- Objections Faced — Daily

The reports are connected to AWS QuickSight for interactive filtering, KPI monitoring, and sales performance analysis.

[View AWS QuickSight Dashboards](../quicksight/README.md)
