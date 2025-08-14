import re
import json
import streamlit as st

POS_WORDS = {"good","great","awesome","save","profit","bonus","increase","grow","improve","benefit"}
NEG_WORDS = {"bad","worse","poor","debt","late","fee","penalty","loss","drop","risk"}

MONEY_RE = re.compile(r"\b(?:INR|Rs\.?|₹|USD|\$)?\s?\d{1,3}(?:,\d{3})*(?:\.\d+)?\b", re.I)
CATEGORY_RE = re.compile(r"\b(rent|grocer(?:y|ies)|food|dining|transport|travel|fuel|utilities|shopping|education|emi|loan|insurance|invest(?:ment|ing)?)\b", re.I)

def _sentiment(text: str) -> float:
    tokens = re.findall(r"[a-zA-Z']+", text.lower())
    score = sum(1 for t in tokens if t in POS_WORDS) - sum(1 for t in tokens if t in NEG_WORDS)
    return score / max(1, len(tokens))

def _tone(user_type: str, base: str) -> str:
    if user_type == "Student":
        return f"In simple terms: {base} Tip: build a small emergency fund first."
    return f"Professional view: {base} Consider tax efficiency and risk-adjusted returns."

def run():
    st.markdown("""
    <div style='backdrop-filter: blur(6px); background: rgba(255,255,255,0.6); 
                padding: 18px 28px; border-radius: 18px; display:inline-block;'>
        <h2>🔍 NLU Analysis</h2>
    </div>
    """, unsafe_allow_html=True)

    user_type = st.radio("Select user type", ["Student","Professional"], horizontal=True)
    text = st.text_area("Enter input here:", height=180, placeholder="e.g., I spent ₹8,000 on rent and ₹3,500 on groceries last month. How can I save more?")
    if st.button("Send"):
        entities = {"money": MONEY_RE.findall(text), "categories": list(set(m.group(1).lower() for m in CATEGORY_RE.finditer(text)))}
        senti = _sentiment(text)
        polarity = "positive" if senti > 0.02 else ("negative" if senti < -0.02 else "neutral")
        intents = []
        if re.search(r"save|budget|reduce|cut", text, re.I):
            intents.append("saving_advice")
        if re.search(r"tax|tds|deduction|80C|itr", text, re.I):
            intents.append("tax_query")
        if re.search(r"invest|sip|mutual|stock|fd|nps|pf", text, re.I):
            intents.append("investment_query")

        base = f"Sentiment looks {polarity}. I found amounts: {entities['money']} and categories: {entities['categories']}. Intents: {intents or ['general_query']}."
        st.success(_tone(user_type, base))

        st.json({"sentiment": polarity, "entities": entities, "intents": intents or ["general_query"]})

    if st.button("⬅ Back"):
        st.session_state['page'] = 'home'
