import streamlit as st
import requests

#  https://customer-segmentation-cudd6hkflnpszudth7vwvf.streamlit.app/

API_URL = "https://customer-segmentation-ae94.onrender.com/predict"

st.set_page_config(page_title="Customer Segmentation", layout="wide")
st.title("Customer Segmentation Predictor")
st.write("Enter customer details below to predict their segment.")

with st.form("prediction_form"):
    st.subheader("Demographics & Campaign")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        income = st.number_input("Yearly Income", min_value=1.0, value=58138.0, step=500.0)
        year_birth = st.number_input("Year of Birth", min_value=1900, max_value=2026, value=1957, step=1)
    with col2:
        education = st.selectbox("Education", ["Basic", "Graduation", "Master", "2n Cycle", "PhD"], index=1)
        response_label = st.selectbox("Accepted Last Campaign? (Response)", ["No", "Yes"], index=1)
        response = 1 if response_label == "Yes" else 0
    with col3:
        kidhome = st.number_input("Number of Kids at Home", min_value=0, value=0, step=1)
        teenhome = st.number_input("Number of Teens at Home", min_value=0, value=0, step=1)

    st.subheader("Amount Spent on Products")
    col4, col5, col6 = st.columns(3)
    
    with col4:
        mnt_wines = st.number_input("Wine", min_value=0, value=635, step=10)
        mnt_fruits = st.number_input("Fruits", min_value=0, value=88, step=10)
    with col5:
        mnt_meat = st.number_input("Meat Products", min_value=0, value=546, step=10)
        mnt_fish = st.number_input("Fish Products", min_value=0, value=172, step=10)
    with col6:
        mnt_sweet = st.number_input("Sweet Products", min_value=0, value=88, step=10)
        mnt_gold = st.number_input("Gold Products", min_value=0, value=88, step=10)

    st.subheader("Purchase Channels & Web Activity")
    col7, col8, col9 = st.columns(3)
    
    with col7:
        num_deals = st.number_input("Deals Purchases", min_value=0, value=3, step=1)
        num_web = st.number_input("Web Purchases", min_value=0, value=8, step=1)
    with col8:
        num_catalog = st.number_input("Catalog Purchases", min_value=0, value=10, step=1)
        num_store = st.number_input("Store Purchases", min_value=0, value=4, step=1)
    with col9:
        num_web_visits = st.number_input("Web Visits Last Month", min_value=1, value=7, step=1)

    submitted = st.form_submit_button("Predict Segment")

if submitted:
    payload = {
        "Income": income,
        "Year_Birth": int(year_birth),
        "Response": response,
        "Education": education,
        "Kidhome": int(kidhome),
        "Teenhome": int(teenhome),
        "MntWines": int(mnt_wines),
        "MntFruits": int(mnt_fruits),
        "MntMeatProducts": int(mnt_meat),
        "MntFishProducts": int(mnt_fish),
        "MntSweetProducts": int(mnt_sweet),
        "MntGoldProds": int(mnt_gold),
        "NumDealsPurchases": int(num_deals),
        "NumWebPurchases": int(num_web),
        "NumCatalogPurchases": int(num_catalog),
        "NumStorePurchases": int(num_store),
        "NumWebVisitsMonth": int(num_web_visits)
    }

    try:
        res = requests.post(API_URL, json=payload)
        print(res)
        if res.status_code == 200:
            data = res.json()
            st.success(f"Predicted Customer Cluster: **{data['Customer Type']}**")
        else:
            st.error(f"API Error ({res.status_code}): {res.text}")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure it is running on port 8000.")
