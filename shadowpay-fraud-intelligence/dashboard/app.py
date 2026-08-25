import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="ShadowPay", layout="wide")
st.title("ShadowPay — Payment Fraud Intelligence")
st.caption("Synthetic-data portfolio demonstration")

data = Path("data/raw/transactions.csv")
model = Path("models/random_forest.joblib")

if not data.exists():
    st.warning("Run: python src/generate_data.py")
    st.stop()
if not model.exists():
    st.warning("Run: python src/train_model.py")
    st.stop()

df = pd.read_csv(data)
m = joblib.load(model)
features = ["amount","hour","velocity_1h","distance_from_home_km","new_device","foreign_ip","merchant_risk"]

c1,c2,c3 = st.columns(3)
c1.metric("Transactions", f"{len(df):,}")
c2.metric("Fraud Rate", f"{df.fraud.mean()*100:.2f}%")
c3.metric("Avg Amount", f"₹{df.amount.mean():,.0f}")

st.subheader("Transaction Risk Scoring")
amount = st.number_input("Amount (₹)", 100.0, 200000.0, 15000.0)
hour = st.slider("Hour", 0, 23, 14)
velocity = st.slider("Transactions in last hour", 1, 15, 2)
distance = st.number_input("Distance from home (km)", 0.0, 1000.0, 10.0)
new_device = st.checkbox("New device")
foreign_ip = st.checkbox("Foreign IP")
merchant_risk = st.slider("Merchant risk", 0.0, 1.0, .15)

row = pd.DataFrame([{
    "amount":amount,"hour":hour,"velocity_1h":velocity,
    "distance_from_home_km":distance,"new_device":int(new_device),
    "foreign_ip":int(foreign_ip),"merchant_risk":merchant_risk
}])
p = m.predict_proba(row[features])[0,1]
score = p*100
decision = "BLOCK" if score >= 80 else "REVIEW" if score >= 50 else "ALLOW"
st.metric("Risk Score", f"{score:.1f}/100")
st.metric("Decision", decision)

st.subheader("Fraud Analytics")
st.bar_chart(df.groupby("hour").fraud.mean())
st.dataframe(df.head(100), use_container_width=True)
