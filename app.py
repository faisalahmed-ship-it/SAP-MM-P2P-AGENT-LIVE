import os
import json
import re
import pandas as pd
import plotly.express as px
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="SAP MM P2P AI Agent", page_icon="📦", layout="wide")
st.title("📦 SAP MM Procure-to-Pay (P2P) AI Agent")
st.caption("Ask about Org Structure, Materials, Purchase Orders, MIGO, MIRO, or request Bar, Pie, and Line Charts!")

@st.cache_data
def load_data():
    tables = {}
    file_names = ["org_structure", "materials", "purchase_orders", "goods_receipts", "invoices"]
    for name in file_names:
        file_path = os.path.join("data", f"{name}.csv")
        if os.path.exists(file_path):
            tables[name] = pd.read_csv(file_path)
    return tables

sap_tables = load_data()

@st.cache_data
def get_available_models(api_key):
    try:
        client = Groq(api_key=api_key)
        models = [m.id for m in client.models.list().data if "whisper" not in m.id and "guard" not in m.id and "tts" not in m.id]
        return sorted(models) if models else ["openai/gpt-oss-120b"]
    except Exception:
        return ["openai/gpt-oss-120b"]

api_key = os.getenv("GROQ_API_KEY")
available_models = get_available_models(api_key)

with st.sidebar:
    st.header("⚙️ AI Model")
    default_idx = available_models.index("openai/gpt-oss-120b") if "openai/gpt-oss-120b" in available_models else 0
    selected_model = st.selectbox("Active Groq Model:", available_models, index=default_idx)

    st.header("🗄️ SAP MM Data Tables")
    if sap_tables:
        choice = st.selectbox("Select a table to inspect:", list(sap_tables.keys()))
        st.dataframe(sap_tables[choice], use_container_width=True)
    else:
        st.error("No CSV files found in the 'data' folder!")

sap_context = "\n\n".join(
    [f"### TABLE: {name.upper()}\n{df.to_csv(index=False)}" for name, df in sap_tables.items()]
)

SYSTEM_PROMPT = f"""
You are an expert SAP MM & P2P Consultant AI Agent. Answer concisely using ONLY the SAP MM data below.
Cite exact document numbers, material IDs, and check 3-way matches (PO vs MIGO vs MIRO) when asked.

CHART RULE:
If the user asks for any chart, graph, or visual breakdown (bar chart, pie chart, line chart), append a JSON block inside <chart>...</chart> tags at the end:
<chart>
{{"type": "bar", "title": "Chart Title", "labels": ["Label 1", "Label 2"], "values": [100, 200]}}
</chart>
Supported "type" values: "bar", "pie", "line". Choose the type requested by the user (default to "bar").

{sap_context}
"""

def render_message_with_chart(content):
    chart_match = re.search(r"<chart>(.*?)</chart>", content, re.DOTALL)
    clean_text = re.sub(r"<chart>.*?</chart>", "", content, flags=re.DOTALL).strip()
    if clean_text:
        st.markdown(clean_text)
    if chart_match:
        try:
            chart_data = json.loads(chart_match.group(1).strip())
            chart_type = chart_data.get("type", "bar").lower()
            title = chart_data.get("title", "SAP MM Visual")
            df_chart = pd.DataFrame({
                "Category": chart_data["labels"],
                "Value": chart_data["values"]
            })

            if chart_type == "pie":
                fig = px.pie(df_chart, names="Category", values="Value", title=title, hole=0.35)
            elif chart_type == "line":
                fig = px.line(df_chart, x="Category", y="Value", title=title, markers=True)
            else:
                fig = px.bar(df_chart, x="Category", y="Value", title=title, text_auto=True)

            st.plotly_chart(fig, use_container_width=True)
        except Exception:
            pass

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Ask me anything about your SAP Company Codes, Plants, Materials, POs, MIGO, MIRO, or ask for a Bar, Pie, or Line chart!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        render_message_with_chart(msg["content"])

if user_query := st.chat_input("e.g., Show a pie chart of PO spend by vendor..."):
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    client = Groq(api_key=api_key)
    with st.chat_message("assistant"):
        with st.spinner("Analyzing SAP MM data..."):
            response = client.chat.completions.create(
                model=selected_model,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages[-2:],
                temperature=0.1,
            )
            answer = response.choices[0].message.content
            render_message_with_chart(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})