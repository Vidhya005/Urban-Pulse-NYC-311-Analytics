
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Dashboard configuration
st.set_page_config(
    page_title="Urban Pulse Dashboard",
    page_icon="🏙️",
    layout="wide"
)

# Dashboard title
st.title("🏙️ Urban Pulse – NYC 311 Analytics")
st.subheader("New York City Service Request Dashboard")

st.write(
    "Analyze NYC 311 service requests "
    "using interactive data visualizations."
)

# MySQL password
password = st.text_input(
    "Enter your MySQL root password",
    type="password"
)

if password:
    try:
        # Connect to MySQL
        connection_url = URL.create(
            "mysql+pymysql",
            username="root",
            password=password,
            host="localhost",
            port=3306,
            database="urban_pulse"
        )

        engine = create_engine(connection_url)

        # Load database records
        df = pd.read_sql(
            "SELECT * FROM service_requests",
            engine
        )

        st.success("MySQL connected successfully!")

        st.write("Total records:", len(df))

        # Overall summary
        st.subheader("📊 Overall Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Requests", len(df))

        with col2:
            st.metric(
                "Total Complaints",
                df["complaint_type"].nunique()
            )

        with col3:
            st.metric(
                "Total Boroughs",
                df["borough"].nunique()
            )

        # Top 10 complaints
        st.subheader("Top 10 Most Common Complaints")

        top_complaints = (
            df["complaint_type"].value_counts().head(10)
        )

        st.bar_chart(top_complaints)

        # Requests by Borough
        st.subheader("Requests by Borough")

        borough_data = df["borough"].value_counts()

        st.bar_chart(borough_data)

        # Requests by Agency
        st.subheader("Requests by Agency")

        agency_data = df["agency"].value_counts()

        st.bar_chart(agency_data)

        # Requests by Status
        st.subheader("Requests by Status")

        status_data = df["status"].value_counts()

        st.bar_chart(status_data)

        # Average Resolution Time
        st.subheader("Average Resolution Time")

        avg_time = df["resolution_hours"].mean()

        st.metric(
            "Average Resolution Time",
            f"{avg_time:.2f} hours"
        )
        # Borough Filter
        st.subheader("Filter Requests by Borough")

        borough_options = ["All"] + sorted(
            df["borough"].dropna().unique().tolist()
        )

        selected_borough = st.selectbox(
            "Select Borough",
            borough_options
        )

        if selected_borough == "All":
            filtered_df = df
        else:
            filtered_df = df[
                df["borough"] == selected_borough
            ]

        st.write("Filtered Records:", len(filtered_df))
        # Show data table
        st.subheader("Service Request Data")

        st.dataframe(filtered_df.head(100))
        # Project Summary Report
        st.subheader("Download Project Summary")

        report = f"""
URBAN PULSE - NYC 311 ANALYTICS

Total Requests: {len(df)}
Total Complaints: {df['complaint_type'].nunique()}
Total Boroughs: {df['borough'].nunique()}
Average Resolution Time: {avg_time:.2f} hours
"""

        st.download_button(
            label="Download Project Summary",
            data=report,
            file_name="Urban_Pulse_Report.txt",
            mime="text/plain"
        )
        # Download cleaned data
        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Service Request Data",
            data=csv_data,
            file_name="urban_pulse_data.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Database connection failed: {e}")

            