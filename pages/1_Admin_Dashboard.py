import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Admin Dashboard", layout="wide")

st.title("📊 Admin Dashboard - Student Analytics")

# Connect to database
conn = sqlite3.connect("students.db")

# Load data
df = pd.read_sql_query("SELECT * FROM records", conn)

if df.empty:
    st.warning("No student data available yet.")
else:
    st.subheader("📋 All Student Records")
    st.dataframe(df, width="stretch")

    # ----------------------------
    # PASS / FAIL Distribution
    # ----------------------------
    st.subheader("📈 Pass vs Fail Distribution")

    pass_fail_count = df["prediction"].value_counts()

    fig1, ax1 = plt.subplots()
    ax1.bar(pass_fail_count.index, pass_fail_count.values)
    ax1.set_xlabel("Result")
    ax1.set_ylabel("Number of Students")
    st.pyplot(fig1)

    # ----------------------------
    # Average Metrics
    # ----------------------------
    st.subheader("📊 Average Student Metrics")

    avg_study = df["study_hours"].mean()
    avg_attendance = df["attendance"].mean()
    avg_marks = df["previous_marks"].mean()
    avg_assignments = df["assignments"].mean()

    metrics_df = pd.DataFrame({
        "Metric": ["Study Hours", "Attendance", "Previous Marks", "Assignments"],
        "Average Value": [avg_study, avg_attendance, avg_marks, avg_assignments]
    })

    fig2, ax2 = plt.subplots()
    ax2.bar(metrics_df["Metric"], metrics_df["Average Value"])
    plt.xticks(rotation=45)
    st.pyplot(fig2)

    # ----------------------------
    # Download Data Option
    # ----------------------------
    st.subheader("⬇ Download Data")

    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Student Data as CSV",
        data=csv,
        file_name="student_data.csv",
        mime="text/csv",
    )

conn.close()