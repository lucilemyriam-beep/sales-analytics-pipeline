# Seven-Day Automated Pipeline Validation

## 1. Objective

The objective of this validation is to demonstrate that the Sales Analytics Pipeline operates automatically for seven consecutive days without manual execution.

The validation covers data extraction, ingestion, transformation, business reporting, monitoring, and dashboard availability.

## 2. Validation Period

- Start date: December 5, 2026
- End date: December 11, 2026
- Duration: Seven consecutive days
- Execution method: Automated scheduling

## 3. Daily Pipeline Schedule

| Component | Eastern Time | Central Time |
|---|---|---|
| PostgreSQL source refresh | 7:30 AM | 6:30 AM |
| EventBridge Scheduler | 8:00 AM | 7:00 AM |
| AWS Glue extraction | Triggered at 8:00 AM | Triggered at 7:00 AM |
| Snowflake daily task | 9:15 AM | 8:15 AM |
| Recommended daily validation | 11:30 AM | 10:30 AM |

## 4. Validation Criteria

Each daily execution will be evaluated using the following criteria:

- Successful scheduled AWS Glue execution.
- Successful PostgreSQL data extraction.
- S3 extraction files available.
- Extraction manifest and completion marker available.
- Successful Snowflake task execution.
- Successful Bronze data ingestion and reconciliation.
- Successful Silver data transformation.
- Duplicate handling and data quality verification.
- Successful Gold reporting validation.
- Streamlit dashboard availability.
- Successful overall pipeline execution status.
- No unresolved execution errors.

## 5. Seven-Day Execution Tracker

| Day | Date | AWS Glue | S3 | Bronze | Silver | Gold | Streamlit | Overall Status |
|---|---|---|---|---|---|---|---|---|
| Day 1 | 2026-12-05 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 2 | 2026-12-06 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 3 | 2026-12-07 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 4 | 2026-12-08 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 5 | 2026-12-09 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 6 | 2026-12-10 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |
| Day 7 | 2026-12-11 | Pending | Pending | Pending | Pending | Pending | Pending | Pending |

## 6. Evidence Collection

Daily validation evidence will include:

- AWS Glue job execution history.
- Amazon S3 extraction evidence.
- Snowflake task execution history.
- Snowflake pipeline execution logs.
- Data quality and record reconciliation results.
- Streamlit dashboard verification.
- Execution errors and resolutions, if applicable.

## 7. Success Criteria

The validation will be considered successful when seven consecutive automated daily executions have been verified against the validation criteria.

Any failed execution, missing evidence, manual intervention, or data quality issue will be documented.

## 8. Final Validation Summary

- Total planned executions: 7
- Verified successful executions: 0
- Verified failed executions: 0
- Pending verification: 7
- Overall validation status: Pending

This document will be updated throughout the validation period.

Day 1 validation documentation

Day 1 — December 5, 2026
Execution Results
Component	Result
AWS Glue extraction	SUCCESS
AWS Glue execution duration	13 minutes 51 seconds
AWS Glue retries	0
Snowflake Bronze processing	SUCCESS
Snowflake Silver processing	SUCCESS
Snowflake Gold layer	VIEWS_READY
Snowflake execution duration	4 minutes 47 seconds
Overall Snowflake status	SUCCESS
Snowflake error message	None
Batch ID	20261205T130052_0d761cd2

Validation Summary
The December 5 AWS Glue extraction and Snowflake pipeline executions completed successfully at their expected scheduled times. Bronze ingestion and Silver transformation reported success, and the Gold reporting views were marked ready.

Additional checks for manifest reconciliation, completion markers, and dashboard availability are pending independent verification.
AWS Glue Execution Evidence
<img width="1650" height="1255" alt="image" src="https://github.com/user-attachments/assets/8c2ff77c-173d-476b-b321-917722a93ec8" />

Snowflake Pipeline Execution Evidence
<img width="1661" height="1285" alt="image" src="https://github.com/user-attachments/assets/4eb4f384-2593-4ea4-a8ec-bc937471ed25" />

