-- Verify Objections Report business logic

SELECT GET_DDL(
    'VIEW',
    'SALES_ANALYTICS.GOLD.OBJECTIONS_FACED_REPORT_V2'
) AS VIEW_DEFINITION;


-- Final Objections Setter Dashboard Validation
-- September to December 2026

SELECT
    SUM(TOTAL) AS TOTAL_STRATEGY_ACTIVITIES,

    SUM("Money") AS MONEY,
    ROUND(100 * DIV0(SUM("Money"), SUM(TOTAL)), 2)
        AS MONEY_RATE,

    SUM("Partner") AS PARTNER,
    ROUND(100 * DIV0(SUM("Partner"), SUM(TOTAL)), 2)
        AS PARTNER_RATE,

    SUM("Thnk Abt It") AS THINK_ABOUT_IT,
    ROUND(100 * DIV0(SUM("Thnk Abt It"), SUM(TOTAL)), 2)
        AS THINK_RATE,

    SUM("Logistical") AS LOGISTICAL,
    ROUND(100 * DIV0(SUM("Logistical"), SUM(TOTAL)), 2)
        AS LOGISTICAL_RATE,

    SUM("Time") AS TIME_OBJECTIONS,
    ROUND(100 * DIV0(SUM("Time"), SUM(TOTAL)), 2)
        AS TIME_RATE,

    SUM("Trust") AS TRUST,
    ROUND(100 * DIV0(SUM("Trust"), SUM(TOTAL)), 2)
        AS TRUST_RATE,

    SUM("Fear") AS FEAR,
    ROUND(100 * DIV0(SUM("Fear"), SUM(TOTAL)), 2)
        AS FEAR_RATE,

    SUM("No Obj") AS NO_OBJECTIONS,
    ROUND(100 * DIV0(SUM("No Obj"), SUM(TOTAL)), 2)
        AS NO_OBJ_RATE,

    SUM("Other Coaches") AS OTHER_COACHES,
    ROUND(100 * DIV0(SUM("Other Coaches"), SUM(TOTAL)), 2)
        AS OTHER_COACHES_RATE,

    SUM("Value") AS VALUE_OBJECTIONS,
    ROUND(100 * DIV0(SUM("Value"), SUM(TOTAL)), 2)
        AS VALUE_RATE,

    SUM("Hung Up") AS HUNG_UP,
    ROUND(100 * DIV0(SUM("Hung Up"), SUM(TOTAL)), 2)
        AS HUNG_UP_RATE,

    SUM("Wsn't Lkng Fr Wht We Offrd") AS NOT_LOOKING,
    ROUND(
        100 * DIV0(
            SUM("Wsn't Lkng Fr Wht We Offrd"),
            SUM(TOTAL)
        ), 2
    ) AS NOT_LOOKING_RATE

FROM SALES_ANALYTICS.GOLD.OBJECTIONS_FACED_REPORT_V2

WHERE REPORT_DATE >= '2026-09-01'
  AND REPORT_DATE < '2027-01-01';