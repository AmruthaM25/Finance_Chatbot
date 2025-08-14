import json
import streamlit as st

TEMPLATE = {
    "income": 240000,  # annual
    "expenses": {
        "rent": 96000,
        "groceries": 36000,
        "transport": 12000,
        "dining_out": 12000,
        "utilities": 6000
    }
}

def _parse_json(s: str):
    try:
        return json.loads(s)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")
        return None

def _summarize(data: dict, user_type: str):
    income_y = float(data.get("income", 0))
    expenses = data.get("expenses", {})
    total_exp_y = sum(float(v) for v in expenses.values())
    savings_y = max(0.0, income_y - total_exp_y)
    income_m = income_y / 12.0
    total_exp_m = total_exp_y / 12.0
    savings_m = savings_y / 12.0
    savings_rate = (savings_y / income_y * 100.0) if income_y else 0.0

    bullets = []
    if savings_rate < 20:
        bullets.append("Savings rate below 20%. Aim for 20–30% by trimming variable spends.")
    if expenses.get("dining_out", 0) > 0.1*income_y:
        bullets.append("Dining-out >10% of income — try weekly caps or home-cooking challenges.")
    if expenses.get("transport", 0) > 0.08*income_y:
        bullets.append("Transport cost seems high — consider passes, pooling, or WFH days.")

    if user_type == "Student":
        tone = "Keep it simple: focus on a tiny emergency fund (₹10–20k) and a recurring deposit; learn with small SIPs."
    else:
        tone = "Consider §80C/80D/80CCD deductions, debt repayment priority, and goal-based SIPs for 3–5y targets."

    return {
        "annual": {"income": income_y, "expenses": total_exp_y, "savings": savings_y},
        "monthly": {"income": income_m, "expenses": total_exp_m, "savings": savings_m},
        "savings_rate": savings_rate,
        "highlights": bullets,
        "persona_note": tone
    }

def run():
    st.markdown("""
    <div style='backdrop-filter: blur(6px); background: rgba(255,255,255,0.6); 
                padding: 18px 28px; border-radius: 18px; display:inline-block;'>
        <h2>🔥 Budget Summary</h2>
    </div>
    """, unsafe_allow_html=True)

    user_type = st.radio("Select user type", ["Student","Professional"], horizontal=True)
    default = json.dumps(TEMPLATE, indent=2)
    text = st.text_area("Enter input here (annual data):", height=220, value=default)

    if st.button("Send"):
        data = _parse_json(text)
        if data:
            out = _summarize(data, user_type)
            st.code(f"""Prompt*:\nAnnual Income: ₹{out['annual']['income']:,.0f}\nMonthly Income: ₹{out['monthly']['income']:,.0f}\nSavings Rate: {out['savings_rate']:.1f}%\nNotes: {out['persona_note']}\n\nHighlights:\n- """ + "\n- ".join(out['highlights']) if out['highlights'] else "Prompt*:\nAll good!", language="markdown")
            st.json(out)

    if st.button("⬅ Back"):
        st.session_state['page'] = 'home'
