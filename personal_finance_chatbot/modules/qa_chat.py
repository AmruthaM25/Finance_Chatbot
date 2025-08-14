import re
import streamlit as st
from typing import Dict
from config.credentials import IBMConfig, has_ibm

# Optional IBM Watson imports are inside the function to avoid import errors when unused.

KB: Dict[str, str] = {
    "what is 80c": "Section 80C allows up to ₹1.5 lakh deduction via ELSS, PPF, EPF, life insurance premiums, etc.",
    "how to save tax": "Use 80C/80D/80CCD, NPS, HRA, home-loan interest (Sec 24), and optimize capital gains holding periods.",
    "what is sip": "A Systematic Investment Plan invests a fixed amount periodically into a mutual fund to average cost.",
    "emergency fund": "Keep 3–6 months of expenses in a liquid/FD account for emergencies.",
    "student savings": "Track spends, use student discounts, start tiny SIPs, avoid high-interest credit.",
    "professional savings": "Maximize EPF/NPS, buy adequate term insurance, automate diversified SIPs."
}

def _fallback_answer(q: str) -> str:
    ql = q.lower()
    for k, v in KB.items():
        if k in ql:
            return v
    if re.search(r"invest|sip|mutual|stock|fd|nps|pf", ql):
        return "Start with goals and risk profile. Consider diversified index funds via monthly SIPs; keep emergency fund first."
    if re.search(r"tax|deduction|80c|80d|tds|itr", ql):
        return "Common routes: 80C (₹1.5L), 80D (health insurance), 80CCD(1B) (NPS extra ₹50k), HRA/standard deduction as eligible."
    if re.search(r"save|budget|reduce", ql):
        return "Follow 50/30/20 as a baseline; automate savings at salary credit and set weekly spend caps."
    return "I didn't find a direct answer, but try asking about tax, saving, or investment topics."

def run():
    st.markdown("""
    <div style='backdrop-filter: blur(6px); background: rgba(255,255,255,0.6); 
                padding: 18px 28px; border-radius: 18px; display:inline-block;'>
        <h2>💬 Q&A</h2>
    </div>
    """, unsafe_allow_html=True)

    persona = st.radio("Select user type", ["Student","Professional"], horizontal=True)
    q = st.text_area("Enter input here:", height=160, placeholder="e.g., How can I reduce my taxes with 80C and 80D?")
    if st.button("Send") and q.strip():
        if has_ibm():
            try:
                from ibm_watson import AssistantV2
                from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
                cfg = IBMConfig()
                authenticator = IAMAuthenticator(cfg.API_KEY)
                assistant = AssistantV2(version='2021-11-27', authenticator=authenticator)
                assistant.set_service_url(cfg.SERVICE_URL)
                resp = assistant.message_stateless(assistant_id=cfg.ASSISTANT_ID,
                                                   input={'message_type': 'text','text': q}).get_result()
                text = resp['output']['generic'][0]['text']
            except Exception as e:
                text = _fallback_answer(q) + f"\n\n(Note: Watson call failed — using local answer. {e})"
        else:
            text = _fallback_answer(q)

        if persona == "Student":
            text = "Simple take: " + text
        else:
            text = "Professional view: " + text

        st.success(text)

    if st.button("⬅ Back"):
        st.session_state['page'] = 'home'
