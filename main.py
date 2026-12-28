import streamlit as st
import pandas as pd
import plotly.express as px
from langchain_ollama import OllamaLLM
import json

def get_llm(model_name="llama3"):
    return OllamaLLM(model=model_name, format="json")

def query_llm_for_json(question, df_columns, model_name="llama3"):
    llm = get_llm(model_name)
    prompt = f"""
You are a data analysis assistant. The dataset columns are: {df_columns}.
The user question is: "{question}".
Return ONLY valid JSON with these keys:
- operation: "filter", "aggregate", "plot", or "describe"
- columns: list of columns involved
- filters: a dict of column: value for filtering (if any)
- aggregation: sum, mean, count, etc. (if applicable)
- plot_type: bar, line, pie (if applicable)
"""
    result = llm.invoke(prompt)
    return result

def apply_operation(df, instructions):
    try:
        instr = json.loads(instructions)
    except json.JSONDecodeError:
        st.error("Could not parse LLM output as JSON")
        return df

    op = instr.get("operation")

    if op == "filter" and instr.get("filters"):
        for col, val in instr["filters"].items():
            if col in df.columns:
                df = df[df[col] == val]

    elif op == "aggregate":
        group_cols = instr.get("columns", [])
        agg_func = instr.get("aggregation", "mean")

        # Remove duplicate columns before grouping
        df = df.loc[:, ~df.columns.duplicated()]

        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        group_cols = [col for col in group_cols if col in df.columns]

        if group_cols:
            grouped = df.groupby(group_cols)[numeric_cols].agg(agg_func)

            # Check for columns in index that also exist in columns
            index_cols = [col for col in grouped.index.names if col in grouped.columns]
            if index_cols:
                df = grouped.reset_index(drop=True)
            else:
                df = grouped.reset_index()
        else:
            df = df[numeric_cols].agg(agg_func).to_frame().T

    elif op == "plot":
        plot_type = instr.get("plot_type")
        cols = instr.get("columns", [])
        if plot_type and len(cols) >= 2:
            x_col, y_col = cols[0], cols[1]
            if x_col in df.columns and y_col in df.columns:
                if plot_type == "bar":
                    fig = px.bar(df, x=x_col, y=y_col)
                    st.plotly_chart(fig)
                elif plot_type == "line":
                    fig = px.line(df, x=x_col, y=y_col)
                    st.plotly_chart(fig)
                elif plot_type == "pie":
                    fig = px.pie(df, names=x_col, values=y_col)
                    st.plotly_chart(fig)

    elif op == "describe":
        st.write(df.describe())

    return df

st.set_page_config(page_title="Insurance Data NL Tool (Ollama)", layout="wide")
st.title("Data Analysis Tool for Insurance Data using LLM")

uploaded_file = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])

# Streamlit reruns the script on every click, so remember that the sample was chosen
if st.button("Load sample dataset"):
    st.session_state["use_sample"] = True

df = None
if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
elif st.session_state.get("use_sample"):
    df = pd.read_csv("sample_insurance_claims.csv")

if df is not None:
    st.write("### Data Preview", df.head())

    query = st.text_input("Ask a question about the data (e.g., 'Show average claim amount by state')")
    model_choice = st.selectbox("Choose Ollama model", ["llama3", "mistral", "gemma"])

    if st.button("Run Query"):
        cols = list(df.columns)
        llm_output = query_llm_for_json(query, cols, model_name=model_choice)
        st.write("**LLM Output (raw):**", llm_output)
        df_result = apply_operation(df, llm_output)
        st.write("### Result", df_result)
else:
    st.info("Upload a dataset or load the sample to start.")
