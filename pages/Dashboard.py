import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ops Dashboard", page_icon="📊", layout="wide")

# --- CUSTOM CSS INJECTION (The "Linear" Aesthetic) ---
def inject_custom_css():
    st.markdown("""
        <style>
            .stTextArea textarea { background-color: #181A1F !important; color: #EAEAEA !important; border: 1px solid #2B2F36 !important; border-radius: 6px !important; padding: 12px !important; }
            .stTextArea textarea:focus { border-color: #5E6AD2 !important; box-shadow: 0 0 0 1px #5E6AD2 !important; }
            .stButton>button { background-color: #181A1F !important; color: #EAEAEA !important; border: 1px solid #3C414B !important; border-radius: 6px !important; font-weight: 500 !important; transition: all 0.2s; }
            .stButton>button:hover { background-color: #2B2F36 !important; border-color: #5E6AD2 !important; color: #FFFFFF !important; }
            .streamlit-expanderHeader { background-color: transparent !important; border-bottom: 1px solid #2B2F36 !important; }
            
            /* Clean up the metric cards */
            div[data-testid="metric-container"] {
                background-color: #181A1F;
                border: 1px solid #2B2F36;
                padding: 15px 20px;
                border-radius: 8px;
            }
        </style>
    """, unsafe_allow_html=True)

# Apply the styles
inject_custom_css()

# --- DASHBOARD UI ---
st.title("Member Love Operations Centre")

# Check if there are any tickets in the system yet
if "tickets" not in st.session_state or len(st.session_state.tickets) == 0:
    st.info("The system is currently empty. Go to the main page and submit a ticket to generate data.")
else:
    # Load all tickets into Pandas
    df = pd.DataFrame(st.session_state.tickets)
    
    # KPIs
    col1, col2, col3 = st.columns(3)
    total_tickets = len(df)
    deflected_tickets = len(df[df["requires_human_escalation"] == False])
    deflection_rate = (deflected_tickets / total_tickets) * 100 if total_tickets > 0 else 0
    avg_ttr_minutes = (df["ttr_seconds"].mean()) / 60
    
    col1.metric("Total Support Volume", total_tickets)
    col2.metric("AI Deflection Rate", f"{deflection_rate:.1f}%")
    col3.metric("Avg Time-to-Resolution", f"{avg_ttr_minutes:.1f} mins")
    
    st.divider()
    
    # Charts with Premium, High-Contrast Hex Colors
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.subheader("Escalation Volume by Category")
        # Primary Brand: Indigo
        st.bar_chart(df["intent_category"].value_counts(), color="#5E6AD2")
        
        st.subheader("Severity Distribution")
        # High-Contrast Accent: Muted Coral/Rust
        st.bar_chart(df["severity_score"].value_counts().sort_index(), color="#D96D55")

    with chart_col2:
        st.subheader("Global Language Routing Load")
        # Neutral Baseline: Deep Slate
        st.bar_chart(df["detected_language"].value_counts(), color="#3B4252")
        
        st.subheader("Raw Data Feed")
        st.dataframe(df[["intent_category", "severity_score", "detected_language", "requires_human_escalation"]], use_container_width=True)