# Personal Finance Chatbot: Intelligent Guidance for Savings, Taxes, and Investments

A ready-to-run Streamlit web app that demonstrates a personal finance assistant
with four functions: **NLU Analysis**, **Q&A**, **Budget Summary**, and **Spending Insights**.

Tech used: **Python, Streamlit, IBM Watson (optional), HuggingFace/Granite (optional)**.
The app runs fully offline with smart rule-based fallbacks; if you provide
IBM credentials in `config/credentials.py` or environment variables, the app will
call Watson Assistant for Q&A automatically.

## Folder Structure

```
personal_finance_chatbot/
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   └── home_bg.jpg
├── modules/
│   ├── nlu_analysis.py
│   ├── budget_summary.py
│   ├── spending_insights.py
│   └── qa_chat.py
└── config/
    └── credentials.py
```

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Optional: IBM Watson Assistant
Set values in `config/credentials.py` **or** via environment variables:
`IBM_API_KEY`, `IBM_SERVICE_URL`, `ASSISTANT_ID`.

If present, Q&A will use Watson Assistant v2 `message_stateless`. Otherwise,
a local retrieval-based fallback is used.

## Notes
- The UI background uses `assets/home_bg.jpg` (provided).
- No external downloads are required to run the default app.
