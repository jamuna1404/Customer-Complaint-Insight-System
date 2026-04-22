import streamlit as st
import pandas as pd
from src.insight_generator import generate_insights
from src.preprocessing import preprocess_data
import sqlite3
from src.database_manager import DB_PATH
def save_run(filename):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO analysis_runs (filename, timestamp)
        VALUES (?, datetime('now'))
    """, (filename,))
    conn.commit()
    conn.close()

st.set_page_config(page_title="CCIS Studio", layout="wide")

# --- SESSION INIT ---
if "summary_data" not in st.session_state:
    st.session_state.summary_data = None
if "last_processed" not in st.session_state:
    st.session_state.last_processed = None

# --- HEADER (UPDATED WITH HOME BUTTON) ---
h1, h2, h3 = st.columns([6, 2, 2])

with h1:
    st.title("📊 Customer Complaint Insight System")

with h2:
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")   # 👈 GO BACK TO HOME

with h3:
    if st.button("➕ New Analysis", use_container_width=True):
        st.session_state.clear()
        st.rerun()

st.divider()

# --- LAYOUT ---
left, center, right = st.columns([1, 2.5, 1.2])

# =========================
# LEFT PANEL (UPLOAD)
# =========================
with left:
    st.subheader("📂 Upload Data")

    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded_file:
        st.success(uploaded_file.name)

        if st.session_state.last_processed != uploaded_file.name:
            with st.spinner("Processing data..."):
                df = pd.read_csv(uploaded_file)
                df = preprocess_data(df)
                summary_df = generate_insights(df)

                st.session_state.summary_data = summary_df
                st.session_state.last_processed = uploaded_file.name

            st.toast("Analysis completed successfully")

# =========================
# CENTER PANEL (DASHBOARD)
# =========================
with center:

    if st.session_state.summary_data is None:
        st.markdown("""
        <div style='text-align:center; margin-top:120px; color:#888;'>
        <h2>📂 Upload a dataset to begin</h2>
        <p>Your insights will appear here</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        summary = st.session_state.summary_data

        # --- EXECUTIVE SUMMARY ---
        st.subheader("📌 Executive Summary")

        total = summary['total_complaints'].sum()
        negative = summary['negative'].sum()
        top_issue = summary.sort_values(by='total_complaints', ascending=False).iloc[0]
        critical = summary[summary['priority_level'].str.contains('Critical')]

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total", total)
        c2.metric("Negative", negative)
        c3.metric("Top Issue", top_issue['issue_type'])
        c4.metric("Critical", len(critical))

        st.divider()

        # --- TABLE ---
        with st.expander("📊 Detailed Summary", expanded=True):
            st.dataframe(summary, use_container_width=True)

        st.divider()

        # --- CHARTS ---
        st.subheader("📊 Visual Insights")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Complaint Volume**")
            st.bar_chart(summary.set_index('issue_type')['total_complaints'])

        with col2:
            st.markdown("**Negative Ratio**")
            summary['negative_ratio'] = summary['negative'] / summary['total_complaints']
            st.bar_chart(summary.set_index('issue_type')['negative_ratio'])

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("**Sentiment Distribution**")
            st.bar_chart(summary.set_index('issue_type')[['negative', 'neutral', 'positive']])

        with col4:
            st.markdown("**Priority Distribution**")
            st.bar_chart(summary['priority_level'].value_counts())

        st.info(f"🔍 Key Insight: '{top_issue['issue_type']}' is the most frequent complaint category.")

# =========================
# RIGHT PANEL (REPORT)
# =========================
with right:

    if st.session_state.summary_data is not None:
        summary = st.session_state.summary_data

        st.subheader("📊 Report")

        total = summary['total_complaints'].sum()
        negative = summary['negative'].sum()
        top_issue = summary.sort_values(by='total_complaints', ascending=False).iloc[0]
        critical = summary[summary['priority_level'].str.contains('Critical')]

        st.metric("Total Complaints", total)
        st.metric("Critical Issues", len(critical))

        st.bar_chart(summary.set_index('issue_type')[['negative', 'positive']])

        st.warning(f"Top Issue: {top_issue['issue_type']}")

        # --- TEXT REPORT ---
        report_text = f"""
CUSTOMER COMPLAINT ANALYSIS REPORT
----------------------------------

Total Complaints Analyzed: {total}

Overall Sentiment:
- Total Negative Complaints: {negative}

Key Findings:
- The most frequent issue category is '{top_issue['issue_type']}' with {top_issue['total_complaints']} complaints.
"""

        if not critical.empty:
            report_text += f"- There are {len(critical)} critical issue categories requiring immediate attention.\n"

        report_text += """
Recommendations:
- Focus on high-frequency issues first
- Prioritize critical complaints immediately
- Monitor sentiment trends regularly

Generated by CCIS Insight Engine
"""

        st.text_area("📄 Report Preview", report_text, height=200)

        st.download_button(
            "⬇️ Download Report",
            report_text,
            "complaint_report.txt",
            "text/plain",
            use_container_width=True
        )