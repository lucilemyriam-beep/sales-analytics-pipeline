# Seven-Day Automated Pipeline Validation

## 1. Objective

The objective of this validation is to demonstrate that the Sales Analytics Pipeline operates automatically for seven consecutive days through scheduled data extraction, ingestion, transformation, and analytical processing.

## 2. Validation Period

- Start date: December 5, 2026
- End date: December 11, 2026
- Duration: Seven consecutive days
- Execution method: Automated scheduling
- Final execution validation status: PASSED
- Execution success rate: 100%

## 3. Daily Pipeline Schedule

| Component | Eastern Time | Central Time |
|---|---|---|
| PostgreSQL source refresh | 7:30 AM | 6:30 AM |
| Amazon EventBridge Scheduler | 8:00 AM | 7:00 AM |
| AWS Glue extraction | 8:00 AM | 7:00 AM |
| Snowflake daily task | 9:15 AM | 8:15 AM |

## 4. Seven-Day Execution Summary

| Metric | Result |
|---|---:|
| Expected execution days | 7 |
| Actual execution days | 7 |
| Successful AWS Glue executions | 7 |
| Successful Snowflake executions | 7 |
| Failed executions during validation | 0 |
| AWS Glue retries during validation | 0 |
| Successful extraction manifests | 7 |
| S3 completion markers | 7 |
| Execution success rate | 100% |

All seven scheduled Snowflake pipeline executions completed successfully, with successful Bronze and Silver processing, Gold views ready, and no reported pipeline errors.

## 5. Seven-Day Execution Tracker

| Day | Date | AWS Glue | S3 Control Files | Bronze | Silver | Gold | Overall |
|---|---|---|---|---|---|---|---|
| Day 1 | 2026-12-05 | Success | Verified | Success | Success | Views Ready | Success |
| Day 2 | 2026-12-06 | Success | Verified | Success | Success | Views Ready | Success |
| Day 3 | 2026-12-07 | Success | Verified | Success | Success | Views Ready | Success |
| Day 4 | 2026-12-08 | Success | Verified | Success | Success | Views Ready | Success |
| Day 5 | 2026-12-09 | Success | Verified | Success | Success | Views Ready | Success |
| Day 6 | 2026-12-10 | Success | Verified | Success | Success | Views Ready | Success |
| Day 7 | 2026-12-11 | Success | Verified | Success | Success | Views Ready | Success |

## 6. Source Data Extraction Results

| Extraction Date | Extraction Type | Total Records | Status |
|---|---|---:|---|
| 2026-12-05 | Full | 588,380 | Success |
| 2026-12-06 | Full | 591,572 | Success |
| 2026-12-07 | Full | 605,168 | Success |
| 2026-12-08 | Full | 618,584 | Success |
| 2026-12-09 | Full | 617,571 | Success |
| 2026-12-10 | Full | 628,674 | Success |
| 2026-12-11 | Full | 637,394 | Success |
| **Total** | | **4,287,343** | **Success** |

The total represents cumulative full-snapshot extraction volume rather than unique business records.

## 7. Amazon S3 Validation

The Snowflake external stage was inspected to verify extraction control files.

- Seven successful extraction manifests were identified.
- Seven completion markers were identified.
- Fourteen matching control files were returned.
- Extraction manifests contained positive record counts for all seven days.

## 8. Pipeline Execution Performance

| Date | Snowflake Duration (Seconds) | Status |
|---|---:|---|
| 2026-12-05 | 287 | Success |
| 2026-12-06 | 383 | Success |
| 2026-12-07 | 521 | Success |
| 2026-12-08 | 594 | Success |
| 2026-12-09 | 671 | Success |
| 2026-12-10 | 790 | Success |
| 2026-12-11 | 869 | Success |

- Minimum execution duration: 4 minutes 47 seconds
- Maximum execution duration: 14 minutes 29 seconds
- Execution failures: 0

All seven executions completed successfully within the configured task timeout.

## 9. Bronze Layer Data Quality Validation

The following cumulative table counts were captured on December 14, 2026.

| Table | Total Records | Null Payloads | Null Dates |
|---|---:|---:|---:|
| CUSTOM_ACTIVITIES_RAW | 331 | 0 | 0 |
| CLOSE_CRM_USERS_RAW | 218,930 | 0 | 0 |
| LEAD_ACTIVITIES_RAW | 3,036,843 | 0 | 0 |
| LEADS_RAW | 3,583,867 | 0 | 0 |
| **Total** | **6,839,971** | **0** | **0** |

Validation result: PASSED for the tested SQL NULL completeness checks.

All four Bronze tables contain records, with no SQL NULL raw payloads or insertion timestamps identified.

## 10. Silver Layer Data Quality Validation

The following cumulative table counts were captured on December 14, 2026.

| Table | Total Records |
|---|---:|
| CLOSE_CRM_USERS_PROCESSED | 60,419,219 |
| CUSTOM_ACTIVITIES | 44 |
| CUSTOM_ACTIVITIES_ALL_LEADS_DETAILS | 2,851,257 |
| LEAD_ACTIVITIES_PROCESSED | 48,897,750 |
| LEAD_ACTIVITIES_EMAIL | 10,755,561 |
| LEADS_ACTIVITIES_SUMMARY | 48,897,750 |

### Essential Field Validation

| Data Quality Check | Missing Records |
|---|---:|
| Activity ID | 0 |
| Lead ID | 0 |
| Activity timestamp | 0 |

Total activity summary records evaluated: 48,897,750.

Validation result: PASSED for the tested essential-field SQL NULL checks.

## 11. Gold Layer Validation

Fourteen Gold views were identified in the Snowflake Gold schema.

The four required analytical reporting views were confirmed:

- INBOUND_SETTER_DAILY_KPI
- OUTBOUND_SETTER_DAILY_KPI
- CLOSER_MONTHLY_KPI
- OBJECTIONS_FACED_DAILY_KPI

### Duplicate Validation

The ACTIVITIES_DEDUPLICATED view was evaluated using the combined LEAD_ID and ACTIVITY_ID business key.

- Duplicate key groups detected: 0
- Duplicate validation status: PASSED

## 12. Business Intelligence and Reporting

The project initially implemented Streamlit as an interactive reporting solution integrated with Snowflake.

Following SME recommendations, Microsoft Power BI Desktop was also implemented as a reporting solution.

The reporting solutions were developed to support:

1. Inbound Setter Daily Report
2. Outbound Setter Daily Report
3. Closer Monthly Report
4. Objections Faced Daily Report

Final dashboard refresh and cross-platform KPI reconciliation remain to be confirmed separately from the automated execution validation.

## 13. Additional Execution Evidence

AWS Glue continued to execute successfully after the formal seven-day validation period.

Additional successful extraction dates:

- December 12, 2026
- December 13, 2026
- December 14, 2026

These additional executions are excluded from the formal seven-day success-rate calculation.

## 14. Observations and Future Optimization

The pipeline successfully processed seven consecutive daily full-snapshot extractions.

An increase in Snowflake processing duration was observed during the validation period.

Potential future improvements include:

- Incremental extraction and processing.
- More efficient historical snapshot management.
- Improved storage and compute cost optimization.
- Automated data quality alerting.
- Automated batch-level source-to-target reconciliation.

Current cumulative table counts include historical and recurring snapshot records and should not be interpreted as unique business entities.

Batch-level source-to-target reconciliation and automated stage-file cleanup compliance require separate confirmation.

## 15. Final Validation Status

| Validation Component | Status |
|---|---|
| Seven-day AWS Glue execution | Passed |
| Seven-day Snowflake execution | Passed |
| Extraction manifest availability | Passed |
| S3 completion marker availability | Passed |
| Bronze SQL NULL completeness | Passed |
| Silver essential-field completeness | Passed |
| Gold duplicate-key validation | Passed |
| Gold reporting view availability | Passed |
| Batch-level source-to-target reconciliation | Pending confirmation |
| Stage-file cleanup compliance | Pending confirmation |
| Final Streamlit and Power BI verification | Pending confirmation |
| SME review and feedback | Pending |

## 16. Validation Conclusion

The Sales Analytics Pipeline demonstrated successful scheduled execution over seven consecutive days from December 5 through December 11, 2026.

The pipeline achieved a 100% execution success rate with zero reported execution failures during the validation period.

The tested Bronze and Silver completeness checks and Gold duplicate-key checks passed successfully.

The automated execution validation milestone is complete. Remaining reconciliation and reporting checks are documented separately for final project review.

## 17. Supporting Validation Evidence

Supporting screenshots document:

- Seven-day Snowflake pipeline execution history.
- Pipeline execution success-rate calculation.
- AWS Glue job execution history.
- Extraction manifests.
- S3 completion markers.
- Bronze data quality results.
- Silver table record counts.
- Silver essential-field validation.
- Gold duplicate-key validation.
- Gold reporting views.

---

**Project:** Sales Analytics Pipeline

**Author:** Myriam

**Validation review date:** December 14, 2026

**Automated execution validation:** PASSED — 100%
