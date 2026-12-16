import joblib
import numpy as np
import streamlit as st

st.title("Food Demand Prediction")


@st.cache_resource
def load():
    return joblib.load("model.pkl")


bundle = load()
data = bundle["future"]

center = st.selectbox("Fulfilment centre", sorted(data["center_id"].unique()))
rows = data[data["center_id"] == center]
meal = st.selectbox("Meal ID", sorted(rows["meal_id"].unique()))
rows = rows[rows["meal_id"] == meal]
week = st.selectbox("Week", sorted(rows["week"].unique()))

row = rows[rows["week"] == week].head(1).copy()
st.caption(f"{row['category'].iloc[0]} | {row['cuisine'].iloc[0]}")

key = f"{center}-{meal}-{week}"
price = st.number_input("Checkout price", min_value=0.0, value=float(row["checkout_price"].iloc[0]), key="p" + key)
email = st.checkbox("Email promotion", bool(row["emailer_for_promotion"].iloc[0]), key="e" + key)
home = st.checkbox("Featured on homepage", bool(row["homepage_featured"].iloc[0]), key="h" + key)

base = row["base_price"].iloc[0]
row["checkout_price"] = price
row["price_vs_usual"] = price / row["usual_price"]
row["discount_pct"] = (base - price) / base * 100 if base else np.nan
row["emailer_for_promotion"] = int(email)
row["homepage_featured"] = int(home)

orders = max(0, bundle["model"].predict(row[bundle["features"]])[0])
st.metric("Predicted orders", f"{orders:,.0f}")
