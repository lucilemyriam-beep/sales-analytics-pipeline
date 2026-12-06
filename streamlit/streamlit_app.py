
import streamlit as st
import pandas as pd
import os

# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. SNOWFLAKE CONNECTION
# ==========================================

conn = st.connection(
    "snowflake",
    ttl=os.getenv("SNOWFLAKE_CONNECTION_TTL")
)

session = conn.session()

# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📊 Sales Analytics Dashboard")

st.caption(
    "Sales Analytics Pipeline | Snowflake Gold Layer"
)

# ==========================================
# 4. REPORT CONFIGURATION
# ==========================================

reports = {
    "Inbound Setter Daily": {
        "view": "INBOUND_SETTER_DAILY_KPI",
        "date": "TRIAGE_DATE",
        "metrics": [
            "INBOUND_BOOKED",
            "INBOUND_TAKEN",
            "STRATEGY_CALL_BOOKED",
            "TOTAL_SALES"
        ]
    },
    "Outbound Setter Daily": {
        "view": "OUTBOUND_SETTER_DAILY_KPI",
        "date": "REPORT_DATE",
        "metrics": [
            "TOTAL_DIALS",
            "STRATEGY_CALLS_BOOKED",
            "STRATEGY_CALLS_TAKEN",
            "TOTAL_SALES"
        ]
    },
    "Closer Monthly": {
        "view": "CLOSER_MONTHLY_KPI",
        "date": "REPORT_MONTH",
        "metrics": [
            "STRATEGY_CALLS_LOGGED",
            "STRATEGY_CALLS_TAKEN",
            "SUCCESSFUL_CONVERSIONS",
            "TOTAL_SALES"
        ]
    },
    "Objections Faced Daily": {
        "view": "OBJECTIONS_FACED_DAILY_KPI",
        "date": "REPORT_DATE",
        "metrics": [
            "TOTAL_OBJECTIONS"
        ]
    }
}

# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("Sales Analytics")

selected_report = st.sidebar.radio(
    "Select Report",
    list(reports.keys())
)

config = reports[selected_report]

st.header(selected_report + " Report")

# ==========================================
# 6. LOAD GOLD REPORTING DATA
# ==========================================

@st.cache_data(ttl=300)
def load_report(view_name):
    query = f"""
        SELECT *
        FROM SALES_ANALYTICS.GOLD.{view_name}
    """
    return session.sql(query).to_pandas()


df = load_report(config["view"])

if df.empty:
    st.warning("No report data available.")
    st.stop()

date_col = config["date"]

df[date_col] = pd.to_datetime(
    df[date_col],
    errors="coerce"
)

df = df.dropna(subset=[date_col])

if df.empty:
    st.warning("No valid reporting dates available.")
    st.stop()

# ==========================================
# 7. DATE FILTERS
# ==========================================

st.sidebar.subheader("Date Filters")

min_date = df[date_col].min().date()
max_date = df[date_col].max().date()

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date,
    key=f"{selected_report}_start"
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date,
    key=f"{selected_report}_end"
)

if start_date > end_date:
    st.error("Start date must be before end date.")
    st.stop()

filtered_df = df[
    (df[date_col].dt.date >= start_date) &
    (df[date_col].dt.date <= end_date)
].copy()

if filtered_df.empty:
    st.warning("No data for the selected dates.")
    st.stop()

# ==========================================
# 8. KPI SUMMARY CARDS
# ==========================================

st.subheader("Key Performance Indicators")

available_metrics = [
    metric
    for metric in config["metrics"]
    if metric in filtered_df.columns
]

if available_metrics:

    cols = st.columns(len(available_metrics))

    for col, metric in zip(cols, available_metrics):

        total = pd.to_numeric(
            filtered_df[metric],
            errors="coerce"
        ).sum(min_count=1)

        display_value = (
            "N/A" if pd.isna(total)
            else f"{total:,.0f}"
        )

        col.metric(
            metric.replace("_", " ").title(),
            display_value
        )

else:
    st.metric("Report Rows", len(filtered_df))

st.divider()

# ==========================================
# 9. PERFORMANCE CHART
# ==========================================

st.subheader("Performance Trends")

if available_metrics:

    chart_data = filtered_df[
        [date_col] + available_metrics
    ].copy()

    for metric in available_metrics:
        chart_data[metric] = pd.to_numeric(
            chart_data[metric],
            errors="coerce"
        )

    chart_data = (
        chart_data
        .groupby(date_col)[available_metrics]
        .sum(min_count=1)
        .sort_index()
    )

    st.line_chart(chart_data)

else:

    chart_data = (
        filtered_df.groupby(date_col)
        .size()
        .rename("Report Rows")
    )

    st.bar_chart(chart_data)

# ==========================================
# 10. DETAILED REPORT TABLE
# ==========================================

st.subheader("Detailed Report")

filtered_df = filtered_df.sort_values(
    date_col,
    ascending=False
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Total report rows: {len(filtered_df):,}"
)

# ==========================================
# 11. DATA SOURCE
# ==========================================

st.divider()

st.caption(
    f"Data source: SALES_ANALYTICS.GOLD.{config['view']}"
)

st.caption(
    "Reports display available metrics from the "
    "existing Gold reporting models."
)
