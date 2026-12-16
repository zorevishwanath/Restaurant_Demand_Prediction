import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Food Demand Prediction", page_icon="🍲", layout="wide")

# name: (banner start, banner end, chart color, page background)
THEMES = {
    "🌅 Sunset Orange": ("#ff6b35", "#f7b32b", "#ff6b35", "#fff8f2"),
    "🌿 Fresh Green": ("#11998e", "#38ef7d", "#11998e", "#f1fbf6"),
    "🌊 Ocean Blue": ("#1a2980", "#26d0ce", "#1f77b4", "#f2f8fc"),
    "🍇 Royal Purple": ("#5f2c82", "#e96d9a", "#7b3fa0", "#faf5fc"),
    "🍓 Berry Red": ("#8e0e00", "#e65c5c", "#c0392b", "#fff5f5"),
}
start, end, accent, page = THEMES[st.sidebar.selectbox("🎨 Color theme", list(THEMES))]

st.markdown(f"""
<style>
.stApp, [data-testid="stHeader"] {{background: {page}; color: #222;}}
[data-testid="stSidebar"] {{background: white; border-right: 4px solid {accent};}}
.stApp h2, .stApp h3, .stApp label, .stApp label p, [data-testid="stMetricValue"] {{color: #222;}}
[data-testid="stMetric"] {{border-left: 6px solid {accent}; padding-left: .8rem;}}
.banner {{background: linear-gradient(90deg, {start}, {end}); padding: 1.5rem 2rem;
          border-radius: 16px; margin-bottom: 1.2rem;}}
.banner h1, .banner p {{color: white; margin: 0; padding: 0;}}
</style>
<div class="banner"><h1>🍲 Food Demand Prediction</h1>
<p>Plan your kitchen with machine learning forecasts for the coming weeks</p></div>
""", unsafe_allow_html=True)


@st.cache_resource
def load():
    return joblib.load("model.pkl")


bundle = load()
data, model, features = bundle["future"], bundle["model"], bundle["features"]

with st.sidebar:
    st.header("⚙️ Choose options")
    center = st.selectbox("🏬 Fulfilment centre", sorted(data["center_id"].unique()))
    rows = data[data["center_id"] == center]
    names = rows.drop_duplicates("meal_id").set_index("meal_id")
    meal = st.selectbox("🍽️ Meal", sorted(names.index),
                        format_func=lambda m: f"{m} - {names.loc[m, 'category']} ({names.loc[m, 'cuisine']})")
    rows = rows[rows["meal_id"] == meal].sort_values("week").reset_index(drop=True)
    week = st.select_slider("📅 Week", rows["week"].tolist())

    row = rows[rows["week"] == week].head(1).copy()
    key = f"{center}-{meal}-{week}"
    st.subheader("💡 Try a scenario")
    price = st.number_input("Checkout price", min_value=1.0, step=5.0,
                            value=float(row["checkout_price"].iloc[0]), key="p" + key)
    email = st.toggle("📧 Email promotion", bool(row["emailer_for_promotion"].iloc[0]), key="e" + key)
    home = st.toggle("⭐ Featured on homepage", bool(row["homepage_featured"].iloc[0]), key="h" + key)


def predict(frame):
    return np.clip(model.predict(frame[features]), 0, None)


planned = predict(row)[0]

base = row["base_price"].iloc[0]
row["checkout_price"] = price
row["discount_pct"] = (base - price) / base * 100 if base else np.nan
row["price_vs_usual"] = price / row["usual_price"]
row["emailer_for_promotion"] = int(email)
row["homepage_featured"] = int(home)
orders = predict(row)[0]

c1, c2, c3 = st.columns(3)
with c1.container(border=True):
    st.metric("📦 Predicted orders", f"{orders:,.0f}", f"{orders - planned:+,.0f} vs planned")
with c2.container(border=True):
    st.metric("🏷️ Discount", f"{row['discount_pct'].iloc[0]:.1f}%")
with c3.container(border=True):
    st.metric("💰 Expected sales value", f"{orders * price:,.0f}")

st.subheader("📈 Forecast for all coming weeks (planned prices)")
forecast = pd.DataFrame({"Week": rows["week"], "Orders": predict(rows).round().astype(int)})
st.bar_chart(forecast, x="Week", y="Orders", color=accent)

with st.expander("See forecast table"):
    st.dataframe(forecast, hide_index=True, width="stretch")
    st.download_button("⬇️ Download as CSV", forecast.to_csv(index=False),
                       f"forecast_{center}_{meal}.csv", "text/csv")

# Best week for this meal
best = forecast.loc[forecast["Orders"].idxmax()]
st.success(f"🏆 Highest demand: week {best['Week']:.0f} with {best['Orders']:,.0f} orders")

# Total for all weeks
st.info(f"📦 Total expected orders: {forecast['Orders'].sum():,}")

# Table and download
with st.expander("📋 See forecast table"):
    st.dataframe(forecast, hide_index=True)
    st.download_button("⬇️ Download CSV", forecast.to_csv(index=False),
                       "forecast.csv", "text/csv")
