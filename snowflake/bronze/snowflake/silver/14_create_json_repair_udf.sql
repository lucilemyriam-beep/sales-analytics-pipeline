-- SALES ANALYTICS PIPELINE
-- PHASE 3: DEVELOPMENT AND DEPLOYMENT
-- STEP 09: Implement JSON Repair UDF
-- Silver Layer Technical Preparation

USE ROLE ACCOUNTADMIN;
USE WAREHOUSE COMPUTE_WH;
USE DATABASE SALES_ANALYTICS;
USE SCHEMA SILVER;

-- STEP 9.3: Diagnose malformed JSON characters
-- Inspect the area surrounding error position 1256

SELECT
    SUBSTR(
        JSON_OBJECT:"JSON_OBJECT"::VARCHAR,
        1196,
        120
    ) AS ERROR_CONTEXT,
    CHECK_JSON(
        JSON_OBJECT:"JSON_OBJECT"::VARCHAR
    ) AS PARSE_ERROR
FROM SALES_ANALYTICS.BRONZE.CUSTOM_ACTIVITIES_RAW
LIMIT 1;

-- STEP 9.4: Create initial JSON repair UDF
-- Safely parse JSON and Python-style dictionaries
-- Return NULL for payloads that cannot be parsed

CREATE FUNCTION IF NOT EXISTS SALES_ANALYTICS.SILVER.REPAIR_JSON(
    INPUT_TEXT VARCHAR
)
RETURNS VARIANT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.12'
HANDLER = 'repair_json'
AS
$$
import json
import ast

def repair_json(input_text):

    if input_text is None:
        return None

    # Attempt 1: Standard JSON parsing
    try:
        result = json.loads(input_text)
        if isinstance(result, (dict, list)):
            return result
    except (ValueError, TypeError):
        pass

    # Attempt 2: Python dictionary parsing
    try:
        result = ast.literal_eval(input_text)
        if isinstance(result, (dict, list)):
            return json.loads(
                json.dumps(result, allow_nan=False)
            )
    except (ValueError, SyntaxError, TypeError,
            RecursionError, OverflowError):
        pass

    # Return NULL when safe parsing is unsuccessful
    return None
$$;


-- STEP 9.5: Test JSON Repair UDF
-- Evaluate repair success across both affected Bronze tables

WITH REPAIR_TEST AS (

    SELECT
        'CLOSE_CRM_USERS_RAW' AS TABLE_NAME,
        SALES_ANALYTICS.SILVER.REPAIR_JSON(
            JSON_OBJECT:"JSON_OBJECT"::VARCHAR
        ) AS REPAIRED_JSON
    FROM SALES_ANALYTICS.BRONZE.CLOSE_CRM_USERS_RAW

    UNION ALL

    SELECT
        'CUSTOM_ACTIVITIES_RAW',
        SALES_ANALYTICS.SILVER.REPAIR_JSON(
            JSON_OBJECT:"JSON_OBJECT"::VARCHAR
        )
    FROM SALES_ANALYTICS.BRONZE.CUSTOM_ACTIVITIES_RAW

)

SELECT
    TABLE_NAME,
    COUNT(*) AS TOTAL_RECORDS,
    COUNT(
        CASE
            WHEN TYPEOF(REPAIRED_JSON) IN ('OBJECT', 'ARRAY')
            THEN 1
        END
    ) AS REPAIR_SUCCESS,
    COUNT(*) - COUNT(
        CASE
            WHEN TYPEOF(REPAIRED_JSON) IN ('OBJECT', 'ARRAY')
            THEN 1
        END
    ) AS REPAIR_FAILED
FROM REPAIR_TEST
GROUP BY TABLE_NAME
ORDER BY TABLE_NAME;
