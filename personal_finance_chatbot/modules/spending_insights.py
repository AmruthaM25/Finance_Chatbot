import json
import streamlit as st

TEMPLATE = {
    "income": 60000,  # monthly
    "expenses": {
        "rent": 18000,
        "groceries": 6000,
        "transport": 3000,
        "dining_out": 4500,
        "utilities": 2500,
        "shopping": 4000
    }
}

def _parse_json(s: str):
    try:
        return json.loads(s)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")
        return None

def _advice(data: dict, user_type: str):
    inc = float(data.get("income", 0))
    exps = data.get("expenses", {})
    total = sum(float(v) for v in exps.values())
    pct = {k: (float(v)/inc*100 if inc else 0) for k,v in exps.items()}

    tips = []
    if pct.get("dining_out", 0) > 7:
        tips.append("Cap dining-out at 5–7% of income; batch-cook lunches.")
    if pct.get("shopping", 0) > 6:
        tips.append("Use a 24-hour rule for discretionary purchases.")
    if pct.get("transport", 0) > 8:
        tips.append("Check passes/pooling; track fuel efficiency.")
    if pct.get("groceries", 0) > 10:
        tips.append("Plan weekly menus, buy staples in bulk." )

    persona = "Start with a ₹1,000 emergency kitty and a ₹2,000 monthly SIP in an index fund." if user_type == "Student"               else "Keep 6 months’ expenses as emergency, and automate goal-based SIPs; review insurance coverage."

    goals = [
        "Save 10% of income for 3 months to build emergency fund.",
        "Reduce dining-out by 20% next month using a weekly cap.",
        "Automate a monthly SIP (5–15% of income) on salary day."
    ]

    return {"monthly_income": inc, "total_spend": total, "category_pct": pct, 
            "insights": tips, "persona_note": persona, "smart_goals": goals}

def run():
    st.markdown("""
    <div style='backdrop-filter: blur(6px); background: rgba(255,255,255,0.6); 
                padding: 18px 28px; border-radius: 18px; display:inline-block;'>
        <h2>📈 Spending Insights</h2>
    </div>
    """, unsafe_allow_html=True)

    user_type = st.radio("Select user type", ["Student","Professional"], horizontal=True)
    text = st.text_area("Enter input here (monthly data):", height=220, value=json.dumps(TEMPLATE, indent=2))

    if st.button("Send"):
        data = _parse_json(text)
        if data:
            out = _advice(data, user_type)
            st.json(out)

    if st.button("⬅ Back"):
        st.session_state['page'] = 'home'
