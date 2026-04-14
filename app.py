import streamlit as st

st.set_page_config(page_title="NudgeWealth AI", layout="centered")

st.title("💸 NudgeWealth – AI Investment Co-Pilot")
st.write("Plan your investments smartly using AI")

# USER INPUT
income = st.number_input("Monthly Income (₹)", min_value=1000, step=1000)
goal_amount = st.number_input("Target Amount (₹)", min_value=1000, step=1000)
time_years = st.slider("Time to achieve goal (years)", 1, 10, 3)
risk = st.selectbox("Risk Appetite", ["Low", "Medium", "High"])

months = time_years * 12

if st.button("Generate Plan 🚀"):

    monthly_investment = goal_amount / months

    # Risk-based allocation
    if risk == "Low":
        allocation = "70% Debt + 30% Equity"
    elif risk == "Medium":
        allocation = "50% Debt + 50% Equity"
    else:
        allocation = "30% Debt + 70% Equity"

    st.subheader("📊 Your AI Investment Plan")
    st.write(f"👉 Monthly Investment Needed: ₹ {round(monthly_investment, 2)}")
    st.write(f"👉 Suggested Allocation: {allocation}")

    st.info("💡 AI Insight: Stay consistent with your investment to achieve your goal.")

# TRIGGERS
st.subheader("⚡ Smart Investment Triggers")

if st.button("💰 Salary Credited"):
    st.success(f"Invest ₹{int(income * 0.2)} today (20% rule)")

if st.button("📉 Market Dip"):
    st.success("Good time to invest more in equity funds")

if st.button("⚠️ Missed SIP"):
    st.warning("You missed your SIP. Try to stay consistent!")
