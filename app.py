import streamlit as st
from groq import Groq
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Data Assistant", layout="wide")
st.title("AI Data Assistant")
st.write("Upload a CSV file and ask questions about your data in plain English.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head(10))

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    st.subheader("Ask a question about your data")
    question = st.text_input("Your question", placeholder="e.g. Which region has the highest revenue?")

    if question:
        with st.spinner("Analysing..."):
            data_summary = df.describe(include="all").to_string()
            sample = df.head(20).to_string()

            prompt = f"""
You are a data analyst. Analyse the dataset below and answer the question clearly and concisely.
Include specific numbers and percentages where relevant.
If you spot any trends or insights beyond the question, briefly mention them.

Dataset summary:
{data_summary}

Sample rows:
{sample}

Question: {question}
"""
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}]
            )
            st.subheader("Answer")
            st.write(response.choices[0].message.content)