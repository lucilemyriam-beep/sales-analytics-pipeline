-- SALES ANALYTICS PIPELINE
-- PHASE 3: DEVELOPMENT AND DEPLOYMENT
-- Create Snowflake S3 storage integration

USE ROLE ACCOUNTADMIN;

CREATE STORAGE INTEGRATION IF NOT EXISTS SALES_ANALYTICS_S3_INT
    TYPE = EXTERNAL_STAGE
    STORAGE_PROVIDER = 'S3'
    ENABLED = TRUE
    STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::119779825702:role/DEA-Sales-Analytics-Snowflake-Role'
    STORAGE_ALLOWED_LOCATIONS = (
        's3://dea-sales-analytics-landing-dev/test/'
    );

-- Retrieve Snowflake integration details
DESC INTEGRATION SALES_ANALYTICS_S3_INT;
