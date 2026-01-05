import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
from openai import OpenAI

st.set_page_config(page_title='AI Data Analyst', layout='wide')
st.title("AI Data Analyst")
st.caption("Analyse your Data with AI")
st.sidebar.header("🔐API KEY")
api_key = st.sidebar.text_input("Enter your OpenAI API key", type='password')
st.sidebar.markdown("[Get your API key](https://platform.openai.com/api-keys)")

uploaded_file = st.file_uploader("Upload a CSV file", type=['csv'])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview 📂")
    st.dataframe(df.head())
    question = st.text_area("Ask Questions about your data", placeholder='e.g Show sales trend by date')
    
    if st.button("Analyse with AI"):
        if not api_key:
            st.error("Please enter your API key")
        elif not question:
            st.error("Please ask a question")
        else:
            client = OpenAI(api_key=api_key)
            columns = list(df.columns)
            sample = df.head(10).to_dict()
            
            prompt = f"""You are a Data Analyst
            Dataset columns: {columns}
            Sample data: {sample}
            user_question: {question}
            
            1. Explain the answer clearly.
            2. If a chart is needed reply with:
            CHART_TYPE: line / bar / histogram
            X_COLUMN:
            Y_COLUMN:
            TITLE:
            """
            
            with st.spinner("Thinking"):
                response = client.responses.create(
                    model="gpt-4.1-mini",
                    input=prompt
                )
                output = response.output_text
                st.subheader("AI Insights 🧠")
                st.write(output)

                # Parse chart info
                chart_info = {}
                for line in output.splitlines():
                    if ':' in line:
                        key, value = line.split(":", 1)
                        chart_info[key.strip()] = value.strip()

                chart_type = chart_info.get("CHART_TYPE")
                x_col = chart_info.get("X_COLUMN")
                y_col = chart_info.get("Y_COLUMN")
                title = chart_info.get("TITLE", "AI Generated Chart")

            # Plot chart if valid
            if chart_type and y_col in df.columns:
                fig, ax = plt.subplots()
                if chart_type == 'line' and x_col in df.columns:
                    ax.plot(df[x_col], df[y_col])
                elif chart_type == 'bar' and x_col in df.columns:
                    ax.bar(df[x_col], df[y_col])
                elif chart_type == 'histogram':
                    ax.hist(df[y_col])
                
                ax.set_title(title)
                ax.set_xlabel(x_col if x_col else "")
                ax.set_ylabel(y_col)
                
                st.subheader("AI Generated Chart")
                st.pyplot(fig)

                buf = BytesIO()
                fig.savefig(buf, format="png")
                buf.seek(0)
                st.download_button(
                    label="⬇ Download Chart as PNG",
                    data=buf,
                    file_name="ai_chart.png",
                    mime="image/png"
                )
            else:
                st.info("No Valid Chart Suggested by AI.")
