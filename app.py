import streamlit as st
import pandas as pd
from pandasai import SmartDataframe
from pandasai.llm import OpenAI # Hum direct user se key lenge taake code simple rahe

st.set_page_config(page_title="AI Excel Assistant", layout="wide")
st.title("📊 AI-Powered Smart Excel Sheet")

# 1. API Key Input Box
user_key = st.text_input("Apni OpenAI ya Groq API Key yahan dalein:", type="password")

if user_key:
    # AI Model connect karna
    llm = OpenAI(api_token=user_key)
    
    # 2. File Upload Option
    uploaded_file = st.file_uploader("Excel ya CSV file upload karein", type=['csv', 'xlsx'])

    if uploaded_file is not None:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        
        # Table dikhana
        st.subheader("📋 Aap ka Data:")
        st.dataframe(df, use_container_width=True)
        
        # AI Smart Dataframe setup
        smart_df = SmartDataframe(df, config={"llm": llm})
        
        st.markdown("---")
        
        # 3. Command Box
        st.subheader("🤖 AI Command Box")
        user_command = st.text_input("Aap is data ke sath kya karwana chahte hain? (e.g., 'Sales ka sum karo', 'Chart banao')")
        
        if st.button("Run Command ✨") and user_command:
            with st.spinner("AI kaam kar raha hai..."):
                response = smart_df.chat(user_command)
                st.subheader("🎯 Result:")
                st.write(response)
else:
    st.warning("Website chalane ke liye upar apni API key enter karein.")
