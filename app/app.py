from pathlib import Path
import pandas as pd
import streamlit as st
import joblib

st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent

kmeans_model = joblib.load(BASE_DIR / "models" / "kmeans_cseg.pkl")
pca = joblib.load(BASE_DIR / "models" / "pca.pkl")
standard_scaler = joblib.load(BASE_DIR / "models" / "standard_scaler.pkl")

rfm = pd.read_csv(BASE_DIR / "data" / "rfm.csv")

st.title("Customer Segmentation Dashboard")
st.write("RFM Analysis + K-Means Customer Segmentation")

total_customers = rfm["CustomerID"].nunique()
avg_spend = rfm["Monetary"].mean()
best_k = 5
best_silhouette = 0.617

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", f"{total_customers:,}")

with col2:
    st.metric("Average Spend", f"£{avg_spend:,.2f}")

with col3:
    st.metric("Best K", best_k)

with col4:
    st.metric("Silhouette Score", best_silhouette)

st.subheader("Customer Distribution by Segment")

cluster_count = rfm["Cluster"].value_counts().sort_index()
st.bar_chart(cluster_count)

st.subheader("Predict Customer Segment")

recency = st.number_input("Recency (days)", min_value=0, value=30)
frequency = st.number_input("Frequency (number of purchases)", min_value=0, value=5)
monetary = st.number_input("Monetary (total spend £)", min_value=0.0, value=100.0)

cluster_info = {
    0: ("Best Customer", "High-value customer. Offer exclusive rewards and premium deals."),
    1: ("Loyal Customer", "Regular customer. Keep them engaged with personalized offers."),
    2: ("Big Spender", "Customer spends heavily. Recommend premium or bundled products."),
    3: ("Almost Lost", "Customer activity is declining. Send retention campaigns."),
    4: ("Lost Customer", "Customer has not returned for a long time. Offer a win-back discount.")
}

if st.button("Predict Segment"):
    new_customer = pd.DataFrame({
        "Recency": [recency],
        "Frequency": [frequency],
        "Monetary": [monetary]
    })

    new_customer_scaled = standard_scaler.transform(new_customer)
    predicted_cluster = kmeans_model.predict(new_customer_scaled)[0]

    segment_name, recommendation = cluster_info[predicted_cluster]

    st.success(f"Predicted Segment: {segment_name}")
    st.info(recommendation)