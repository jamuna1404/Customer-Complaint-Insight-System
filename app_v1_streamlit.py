import streamlit as st
import pandas as pd
import sqlite3
from src.database_manager import DB_PATH, init_db

st.set_page_config(page_title="CCIS | My Insights", layout="wide", initial_sidebar_state="collapsed")

# --- STYLE ---
st.markdown("""
<style>
[data-testid="stSidebar"] { display: none; }

/* Background */
.stApp {
    background: linear-gradient(to right, #eef2ff, #f8fafc);
}

/* 🎯 TARGET REAL STREAMLIT CONTAINER */
div[data-testid="stContainer"] {
    background-color: #ffffff !important;
    border: 1px solid #c7ccd6 !important;
    border-radius: 16px !important;
    padding: 18px !important;

    box-shadow: 0 10px 25px rgba(0,0,0,0.12) !important;
    transition: all 0.2s ease-in-out;
}

/* Hover */
div[data-testid="stContainer"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 32px rgba(0,0,0,0.18) !important;
    border-color: #6F42C1 !important;
}

/* Buttons */
.stButton>button {
    border-radius: 10px;
}

/* Title */
h1, h3 {
    color: #2D2F33;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

init_db()

# --- HEADER ---
h1, h2, h3 = st.columns([3,4,3])

with h1:
    st.markdown("### Customer Complaint Insight System")
    st.caption("Analyze customer complaints and generate insights")

with h2:
    f1, f2 = st.columns(2)
    f1.selectbox("", ["Most recent", "A-Z"], label_visibility="collapsed")
    f2.selectbox("", ["All Sources", "CSV"], label_visibility="collapsed")

with h3:
    if st.button("➕ Create new", use_container_width=True):
        st.session_state.pop("selected_run_id", None)
        st.switch_page("pages/upload_analysis.py")

st.markdown("<br>", unsafe_allow_html=True)

# --- DB FETCH ---
conn = sqlite3.connect(DB_PATH)
try:
    runs_df = pd.read_sql("SELECT * FROM analysis_runs ORDER BY run_id DESC", conn)
except:
    runs_df = pd.DataFrame()
conn.close()

# --- DELETE FUNCTION ---
def delete_run(run_id):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM analysis_runs WHERE run_id=?", (run_id,))
    conn.commit()
    conn.close()
    st.rerun()

# --- DATA ---
items = [{"type": "new"}]

if not runs_df.empty:
    items += runs_df.to_dict('records')

# --- GRID ---
cols_per_row = 4

for i in range(0, len(items), cols_per_row):
    cols = st.columns(cols_per_row)

    for j in range(len(cols)):
        if i + j >= len(items):
            continue

        item = items[i + j]

        with cols[j]:

            # CREATE CARD
            if item.get("type") == "new":
                with st.container(border=True):
                    st.markdown("### ➕ Create new notebook")
                    st.caption("Start a new analysis")

                    if st.button("Create Notebook", key=f"create_{i+j}", use_container_width=True):
                        st.session_state.pop("selected_run_id", None)
                        st.switch_page("pages/upload_analysis.py")

            # NORMAL CARD
            else:
                run_id = item['run_id']

                with st.container(border=True):

                    c1, c2 = st.columns([8,1])

                    with c1:
                        st.markdown(f"""
                        <b style='font-size:16px'>{item['filename'][:22]}...</b><br>
                        <span style='color:gray;font-size:12px'>{item['timestamp'][:10]} • 1 source</span>
                        """, unsafe_allow_html=True)

                    with c2:
                        if st.button("⋮", key=f"menu_btn_{run_id}"):
                            st.session_state[f"show_menu_{run_id}"] = not st.session_state.get(f"show_menu_{run_id}", False)

                    st.write("")

                    if st.button("🔍 Open Insight", key=f"open_{run_id}", use_container_width=True):
                        st.session_state['selected_run_id'] = run_id
                        st.switch_page("pages/upload_analysis.py")

                    if st.session_state.get(f"show_menu_{run_id}", False):
                        if st.button("🗑 Delete", key=f"delete_{run_id}", use_container_width=True):
                            delete_run(run_id)

# --- EMPTY STATE ---
if len(items) == 1:
    st.info("No insights yet. Create a new notebook to begin.")
