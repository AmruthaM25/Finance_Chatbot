import base64
import streamlit as st
from modules import nlu_analysis, budget_summary, spending_insights, qa_chat

st.set_page_config(page_title="Personal Finance Chatbot", layout="wide", page_icon="💰")

def set_bg(path: str):
    with open(path, 'rb') as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    css = f"""
    <style>
    .stApp {{
        background: url('data:image/jpg;base64,{b64}') no-repeat center center fixed;
        background-size: cover;
    }}
    .glass {{
        backdrop-filter: blur(6px);
        background: rgba(255,255,255,0.65);
        padding: 22px 30px;
        border-radius: 22px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.15);
        display: inline-block;
    }}
    .big-title {{ text-align:center; font-size: 36px; font-weight: 800; }}
    .subtitle {{ text-align:center; margin-top: 10px; }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def home():
    st.markdown("""
    <div class='glass' style='margin: 18vh auto; display:block;'>
        <div class='big-title'>💰 Personal Finance Chatbot:<br/>Intelligent Guidance for Savings, Taxes, and Investments</div>
    </div>
    <div class='subtitle'><h4>Select one of the functions below</h4></div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🔎 NLU Analysis", use_container_width=True):
            st.session_state['page'] = 'nlu'
    with c2:
        if st.button("🔥 Budget Summary", use_container_width=True):
            st.session_state['page'] = 'budget'
    with c3:
        if st.button("📈 Spending Insights", use_container_width=True):
            st.session_state['page'] = 'insights'
    with c4:
        if st.button("💬 Q&A", use_container_width=True):
            st.session_state['page'] = 'qa'

def router():
    page = st.session_state.get('page', 'home')
    if page == 'home':
        home()
    elif page == 'nlu':
        nlu_analysis.run()
    elif page == 'budget':
        budget_summary.run()
    elif page == 'insights':
        spending_insights.run()
    elif page == 'qa':
        qa_chat.run()

def main():
    set_bg('assets/home_bg.jpg')
    router()

if __name__ == '__main__':
    main()
