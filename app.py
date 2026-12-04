from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Risk Analytics Hub", page_icon="📊", layout="wide")

st.markdown("""
<style>
.hero {background:linear-gradient(115deg,#101f3a,#1d3976 70%,#2755a1);
       border-radius:20px;padding:34px;margin:10px 0 24px;color:white}
.hero h1 {color:white;font-size:36px;margin:0 0 8px}
.hero p {color:#d6e1f5;font-size:16px;margin:0}
div[data-testid="stMetric"] {background:#fff;border:1px solid #e7edf5;
  padding:16px;border-radius:14px}
</style>
<div class="hero">
  <h1>Risk Analytics Hub</h1>
  <p>One workspace for customer churn intelligence and loan default risk analysis.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Choose an analysis workspace")
left, right = st.columns(2, gap="large")
with left:
    st.markdown("### 👥 Customer Churn")
    st.write("Explore customer behaviour, compare churn rates, inspect K-Means segments and identify high-risk groups.")
    st.page_link("pages/1_Customer_Churn.py", label="Open Customer Churn", icon="👥", use_container_width=True)
with right:
    st.markdown("### 💳 Loan Default")
    st.write("Explore the lending dataset, evaluate the trained model, predict an applicant's default risk and score uploaded CSV files.")
    st.page_link("pages/2_Loan_Default.py", label="Open Loan Default", icon="💳", use_container_width=True)

st.divider()
st.caption("Academic demonstration only. Model outputs are exploratory and must not be used as the sole basis for real financial or credit decisions.")
