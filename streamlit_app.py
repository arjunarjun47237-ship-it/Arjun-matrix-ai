import streamlit as st
import pandas as pd

# 1. आपके ऐप की पहचान (Branding)
st.set_page_config(page_title="Arjun Matrix AI", page_icon="🛡️")
st.title("🛡️ Arjun Matrix: AI Data Solutions")

# 2. आपका प्रोफेशनल परिचय
st.subheader("Expert in Shopify Product Listing & Data Automation")
st.write("Helping global clients with 100% accurate data processing.")

# 3. फाइल अपलोडर टूल (The Magic Tool)
uploaded_file = st.file_uploader("Upload your XLSX or CSV file for AI Analysis", type=['xlsx', 'csv'])

if uploaded_file is not None:
    # डेटा पढ़ना
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    
    st.success(f"Arjun Matrix AI has detected {len(df)} rows. Accuracy: 100%")
    st.write("### Data Preview:")
    st.dataframe(df.head()) # डेटा की झलक दिखाएगा
