# Power BI — Sales Analytics Dashboard

## 1. Overview

The Power BI Sales Analytics Dashboard provides interactive business intelligence reporting for the Sales Analytics Pipeline project.

It uses curated Snowflake Gold Layer datasets to analyze sales performance, setter productivity, closer performance, customer objections, and sales conversion activity.

## 2. Technology Stack

- Microsoft Power BI Desktop
- Snowflake
- SQL
- AWS Glue
- Amazon S3
- Amazon EventBridge Scheduler
- Medallion Architecture

## 3. Data Architecture

The Power BI reporting layer consumes business-ready datasets produced by the data engineering pipeline.

**Data flow:**

PostgreSQL → AWS Glue → Amazon S3 → Snowflake Bronze → Silver → Gold → Power BI

## 4. Snowflake Data Sources

| Database | Schema | Reporting Dataset |
|---|---|---|
| SALES_ANALYTICS | GOLD | INBOUND_SETTER_DAILY_KPI |
| SALES_ANALYTICS | GOLD | OUTBOUND_SETTER_DAILY_KPI |
| SALES_ANALYTICS | GOLD | CLOSER_MONTHLY_KPI |
| SALES_ANALYTICS | GOLD | OBJECTIONS_FACED_DAILY_KPI |

## 5. Dashboard Pages

The Power BI deliverable contains eight interactive reporting pages.

### 5.1 Inbound Setter Daily Report

- Inbound bookings
- Inbound calls taken
- Strategy calls booked
- Total sales
- Sales performance by setter
- Date and setter filters

### 5.2 Inbound Daily Trends & Details

- Daily inbound sales trends
- Detailed setter performance table
- Booking and conversion analysis

### 5.3 Outbound Setter Daily Report

- Total dials
- Strategy calls booked
- Strategy calls taken
- Total sales
- Outbound performance by setter
- Date and setter filters

### 5.4 Outbound Daily Trends & Details

- Daily outbound sales trends
- Unique prospects dialed
- Prospecting activities
- Bookings with attendance
- Successful conversions
- Detailed outbound performance table

### 5.5 Closer Monthly Report

- Strategy calls logged
- Strategy calls taken
- Successful conversions
- Total sales
- Sales performance by closer
- Month and closer filters

### 5.6 Closer Monthly Trends & Details

- Monthly sales trends
- No-shows
- Administrative cancellations
- Customer cancellations
- Unknown attendance
- Lost opportunities
- Detailed closer performance table

### 5.7 Objections Faced Daily Report

- Total objections
- Strategy call objections
- Follow-up objections
- Aggregated unique lead counts
- Objection analysis by type
- Date and closer filters

### 5.8 Objections Daily Trends & Details

- Daily objection trends
- Strategy call objection trends
- Follow-up objection trends
- Detailed objection analysis by date, closer, and objection type

## 6. Dashboard Features

- Interactive KPI cards
- Clustered column charts
- Time-series line charts
- Detailed reporting tables
- Date range slicers
- Employee selection filters
- Interactive visual filtering
- Business performance monitoring

## 7. Dashboard Screenshots

Dashboard screenshots will be included in the screenshots directory after reviewing and removing confidential information.

## 8. Quality Assurance and Validation

The dashboard validation process includes:

- Verification of reporting datasets
- KPI reconciliation against Snowflake Gold Layer data
- Date and employee filter testing
- Chart and table consistency checks
- Verification of dashboard page functionality
- Confirmation of the saved Power BI deliverable

All eight reporting pages have been developed. Final source-to-dashboard reconciliation is pending confirmation.

## 9. Power BI Deliverable

**Filename:** Sales_Analytics_Dashboard.pbix

**Format:** Microsoft Power BI Desktop

**Number of dashboard pages:** 8

**Development status:** Completed

**Validation status:** Final reconciliation pending confirmation

The original Power BI file is retained locally for authorized project review and submission.

## 10. Data Security and Privacy

The public repository does not include the original Power BI file, confidential source data, database credentials, employee email addresses, or authentication secrets.

Only approved documentation and anonymized dashboard screenshots should be published.

## 11. Business Value

The dashboard enables business stakeholders to:

- Monitor inbound and outbound sales activities.
- Evaluate setter and closer performance.
- Identify sales conversion opportunities.
- Analyze common customer objections.
- Monitor daily and monthly performance trends.
- Support data-driven business decisions.

## 12. Author

**Myriam**

Data Engineering Project — Sales Analytics Pipeline

Developed as an end-to-end data engineering and business intelligence solution.
