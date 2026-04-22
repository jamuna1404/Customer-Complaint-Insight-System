import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import os
from datetime import datetime

# Standard page config
st.set_page_config(page_title="CCIS | Intelligence Reports", layout="wide")

DB_PATH = "data/complaints.db"

# --- DAY 7 UI POLISH: HEADER ---
st.title("📋 Executive Intelligence & Trend Report")
st.markdown(f"*System Status: Database Connected | Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
st.markdown("---")

# 1. Check if database exists
if not os.path.exists(DB_PATH):
    st.warning("⚠️ No historical data found. Please complete an analysis in **Upload & Analysis** first.")
else:
    conn = sqlite3.connect(DB_PATH)
    
    # Fetch Data for Trends
    runs_df = pd.read_sql("SELECT * FROM analysis_runs", conn)
    
    if runs_df.empty:
        st.info("The database is initialized but contains no records.")
    else:
        # --- SECTION 1: PROJECT IDENTITY ---
        st.header("1. Project Methodology")
        col1, col2 = st.columns(2)
        with col1:
            st.write("""
            **Project Title:** Universal Complaint Insight Engine (CCIS)  
            **Version:** 2.1.0-stable  
            **Pipeline:** spaCy NLP → TF-IDF → K-Means Clustering
            """)
        with col2:
            st.info(f"**Total Analysis Cycles Run:** {len(runs_df)}")

        st.markdown("---")

        # --- SECTION 2: HISTORICAL TRENDS (The "New" Intelligence) ---
        st.header("2. Historical Intelligence Trends")
        
        tab1, tab2 = st.tabs(["📈 Processing Volume", "🌡️ Sentiment Stability"])
        
        with tab1:
            st.subheader("Data Ingestion Growth")
            fig1, ax1 = plt.subplots(figsize=(10, 3))
            ax1.plot(runs_df['timestamp'], runs_df['record_count'], marker='o', color='#3498db', linewidth=2)
            plt.xticks(rotation=45)
            st.pyplot(fig1)
            
        with tab2:
            st.subheader("Negative Sentiment Ratio Trend")
            trend_query = """
                SELECT r.timestamp, AVG(s.negative_ratio) as avg_neg
                FROM analysis_runs r
                JOIN issue_summary s ON r.run_id = s.run_id
                GROUP BY r.run_id
            """
            trend_df = pd.read_sql(trend_query, conn)
            fig2, ax2 = plt.subplots(figsize=(10, 3))
            ax2.bar(trend_df['timestamp'], trend_df['avg_neg'], color='#e74c3c', alpha=0.6)
            ax2.axhline(y=0.7, color='red', linestyle='--', label='Critical Limit')
            plt.xticks(rotation=45)
            st.pyplot(fig2)

        st.markdown("---")

        # --- SECTION 3: LATEST RUN SUMMARY ---
        st.header("3. Latest Priority Audit")
        latest_run_id = runs_df['run_id'].max()
        summary = pd.read_sql(f"SELECT * FROM issue_summary WHERE run_id = {latest_run_id}", conn)
        
        # Display as a clean table
        st.table(summary[['issue_type', 'total_complaints', 'negative_ratio', 'priority_level']])

        # --- SECTION 4: STRATEGIC RECOMMENDATIONS ---
        st.header("4. Automated Recommendations")
        critical_issues = summary[summary['priority_level'] == 'Critical']['issue_type'].tolist()
        
        if critical_issues:
            st.error(f"🚨 **Urgent Action:** {len(critical_issues)} Critical clusters identified: **{', '.join(critical_issues)}**.")
        else:
            st.success("✅ System Stability: No critical severity ratios detected in the latest cycle.")

        # --- DAY 7 UI POLISH: DOWNLOAD ---
        st.markdown("---")
        csv = summary.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Full Audit Log (CSV)",
            data=csv,
            file_name=f"CCIS_Audit_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

    conn.close()

# --- GLOBAL SIDEBAR POLISH ---
with st.sidebar:
    st.markdown("---")
    st.markdown("### 🛠️ System Info")
    st.write("**Project:** CCIS Phase 2")
    st.write("**Engine:** spaCy NLP Cluster")
    st.write("**Storage:** SQLite3 Local")