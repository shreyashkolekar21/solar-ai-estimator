import streamlit as st
import requests

st.title("🌞 Solar Cost Estimator")

bill = st.number_input("Enter Monthly Electricity Bill (₹)", min_value=0.0)

if st.button("Generate Estimate"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/estimate",
            json={"monthly_bill": bill}
        )

        data = response.json()

        st.subheader("📊 Calculation")
        st.write(data["calculation"])

        st.subheader("📄 Proposal")
        st.text(data["proposal"])

    except:
        st.error("⚠️ Backend not running. Please start FastAPI server.")
        st.error("⚠️ Backend not running. Please start FastAPI server.")