# AWS QuickSight Dashboards

## Overview

AWS QuickSight provides interactive business intelligence
reporting for the Sales Analytics Pipeline using Snowflake
Gold reporting views.

## Published Dashboards

### 1. Outbound Setter Dashboard
![Outbound Setter](01_outbound_setter_dashboard.png)

### 2. Inbound Setter Dashboard
![Inbound Setter](02_inbound_setter_dashboard.png)

### 3. Closer Dashboard
![Closer](03_closer_dashboard.png)

### 4. Objections Faced Dashboard
![Objections Faced](04_objections_faced_dashboard.png)

## Key Features

- Snowflake data source integration
- RSA key-pair authentication
- Interactive KPI cards
- Date and performance filters
- Sales performance tables
- Interactive charts and visualizations
- Published business intelligence dashboards

## Data Flow

PostgreSQL → AWS Glue → Amazon S3 → Snowflake
Bronze → Silver → Gold → AWS QuickSight
