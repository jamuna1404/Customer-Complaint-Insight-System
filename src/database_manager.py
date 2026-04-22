import sqlite3
import pandas as pd
from datetime import datetime
import os

# This is where your database file will live
DB_PATH = os.path.join("data", "complaints.db")

def init_db():
    """Create the data folder and tables if they don't exist."""
    if not os.path.exists('data'):
        os.makedirs('data')
        
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Table 1: Logs the file upload details
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis_runs (
            run_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            record_count INTEGER,
            filename TEXT
        )
    ''')
    
    # Table 2: Stores the AI analysis results
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issue_summary (
            run_id INTEGER,
            issue_type TEXT,
            total_complaints INTEGER,
            negative INTEGER,
            neutral INTEGER,
            positive INTEGER,
            negative_ratio REAL,
            priority_level TEXT,
            FOREIGN KEY(run_id) REFERENCES analysis_runs(run_id)
        )
    ''')
    conn.commit()
    conn.close()

def save_run_to_db(filename, record_count, summary_df):
    """Saves the results of a pipeline run to the database."""
    conn = sqlite3.connect(DB_PATH)
    
    # 1. Log the run meta-data
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    run_log = pd.DataFrame([{
        'timestamp': timestamp,
        'record_count': record_count,
        'filename': filename
    }])
    run_log.to_sql('analysis_runs', conn, if_exists='append', index=False)
    
    # Get the ID of the run we just added
    run_id = pd.read_sql("SELECT MAX(run_id) FROM analysis_runs", conn).iloc[0, 0]
    
    # 2. Log the Summary
    temp_summary = summary_df.reset_index().copy()
    temp_summary['run_id'] = run_id
    
    # Ensure columns match our DB table exactly
    temp_summary.to_sql('issue_summary', conn, if_exists='append', index=False)
    
    conn.close()
    return run_id