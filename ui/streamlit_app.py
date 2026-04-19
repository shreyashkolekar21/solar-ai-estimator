import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Solar Estimator", page_icon="🌞")

st.title("🌞 Solar Cost Estimator & Proposal Generator")

st.markdown("Enter your monthly electricity bill to get solar system estimation, cost, and ROI.")

# Input
bill = st.number_input(
    "Enter Monthly Electricity Bill (₹)",
    min_value=0.0,
    step=100.0
)

# Button
if st.button("Generate Estimate"):

    if bill <= 0:
        st.warning("⚠️ Please enter a valid electricity bill.")
    else:
        try:
            # ✅ Use your LIVE backend URL here
            response = requests.post(
                "https://solar-ai-estimator.onrender.com/estimate",
                json={"monthly_bill": bill},
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                st.success("✅ Estimation Generated Successfully")

                # Output
                st.subheader("📊 Calculation Details")
                st.write(data.get("calculation", "No data available"))

                st.subheader("📄 Proposal")
                st.text(data.get("proposal", "No proposal available"))

            else:
                st.error("❌ Failed to fetch data from backend")

        except requests.exceptions.ConnectionError:
            st.error("⚠️ Cannot connect to backend. Please try again later.")

        except requests.exceptions.Timeout:
            st.error("⏳ Request timed out. Backend might be slow (free tier). Try again.")

        except Exception as e:
            st.error(f"⚠️ Unexpected error: {e}")