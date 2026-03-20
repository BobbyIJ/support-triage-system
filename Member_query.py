import streamlit as st
import json
from backend.ai_engine import run_triage_inference

# 1. Page Config (Must be the very first Streamlit command)
st.set_page_config(page_title="Triage", page_icon="⚡", layout="centered")

# 2. Notion-Style CSS Injection
def inject_custom_css():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');

            html, body, [class*="css"] {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
            }
            
            /* Text Area Styling */
            .stTextArea textarea {
                background-color: #191919 !important;
                color: rgba(255, 255, 255, 0.9) !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                border-radius: 4px !important;
                padding: 12px 16px !important;
                font-size: 15px !important;
                line-height: 1.5 !important;
                box-shadow: none !important;
            }
            .stTextArea textarea:focus {
                border-color: rgba(255, 255, 255, 0.3) !important;
                box-shadow: none !important;
            }

            /* Button Styling */
            .stButton>button {
                background-color: rgba(255, 255, 255, 0.05) !important;
                color: rgba(255, 255, 255, 0.9) !important;
                border: 1px solid rgba(255, 255, 255, 0.1) !important;
                border-radius: 4px !important;
                padding: 4px 14px !important;
                font-size: 14px !important;
                font-weight: 500 !important;
                transition: background 0.1s ease-in !important;
            }
            .stButton>button:hover {
                background-color: rgba(255, 255, 255, 0.1) !important;
                border-color: rgba(255, 255, 255, 0.2) !important;
                color: #ffffff !important;
            }
            
            /* Clean up headers */
            header {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)

# Call the CSS immediately
inject_custom_css()

# 3. Database Initialization
if "tickets" not in st.session_state:
    st.session_state.tickets = []

# 4. Minimalist UI Elements
st.title("Dia support triage")
st.markdown("Describe what is going wrong. A colleague will respond shortly if our intelligent assistant can't handle your query.")

user_issue = st.text_area("Issue description", height=120)

# 5. Application Logic
if st.button("Submit issue"):
    if user_issue:
        with st.spinner("Triaging..."):
            try:
                raw_json = run_triage_inference(user_issue)
                ticket_data = json.loads(raw_json)
                
                ticket_data["ttr_seconds"] = 14400 if ticket_data["requires_human_escalation"] else 3
                st.session_state.tickets.append(ticket_data)
                
                st.divider()
                if ticket_data["requires_human_escalation"] == False:
                    st.success("✨ Issue Resolved via Knowledge Base")
                    st.info(ticket_data["auto_response"])
                else:
                    st.warning("⏳ Ticket Escalated to Engineering Queue")
                    st.write(f"**Brief:** {ticket_data['auto_response']}")
                    
                with st.expander("👀 View Extracted JSON Payload"):
                    st.json(ticket_data)
                    
            except Exception as e:
                st.error(f"API Error: Please check your configuration. Details: {e}")