# Customer Segmentation Using RFM Analysis and K-Means Clustering

## Overview

This project performs customer segmentation using **RFM (Recency, Frequency, Monetary) Analysis** and the **K-Means Clustering** algorithm. It processes transactional retail data, groups customers into meaningful segments, visualizes the clusters using PCA, and provides an interactive Streamlit dashboard for predicting the segment of a new customer.

## Features

* Data cleaning and preprocessing
* RFM feature engineering
* Feature scaling using StandardScaler
* Optimal cluster selection using Elbow Method and Silhouette Score
* Customer segmentation using K-Means
* PCA-based cluster visualization
* Interactive Streamlit dashboard
* New customer segment prediction
* Downloadable customer segmentation report

## Project Structure

```text
customer-segmentation/
│
├── app/
│   └── app.py
│
├── data/
│   ├── Online Retail.xlsx
│   └── rfm.csv
│
├── models/
│   ├── kmeans_cseg.pkl
│   ├── pca.pkl
│   └── standard_scaler.pkl
│
├── notebooks/
│   └── cseg.ipynb
│
├── requirements.txt
└── README.md
```

## Dataset

* **Dataset:** Online Retail Dataset
* **Type:** Transactional customer purchase data
* **Features used for segmentation:**

  * Recency
  * Frequency
  * Monetary

## Methodology

### Data Preprocessing

* Removed missing customer IDs
* Removed cancelled transactions
* Removed invalid quantities and prices
* Created Total Amount for each transaction

### RFM Analysis

Each customer is represented by:

* **Recency:** Days since last purchase
* **Frequency:** Number of purchases
* **Monetary:** Total spending

### Feature Scaling

RFM features are standardized using `StandardScaler`.

### K-Means Clustering

The optimal number of clusters was determined using:

* Elbow Method
* Silhouette Score

The final model uses:

* **K = 5**
* **Silhouette Score = 0.617**

### PCA Visualization

Principal Component Analysis reduces the RFM features to two dimensions for cluster visualization.

## Dashboard

The Streamlit dashboard includes:

* Total Customers
* Average Spend
* Best K Value
* Silhouette Score
* Customer Distribution Chart
* New Customer Segment Prediction
* Segment Recommendation

## How to Run

### Clone the repository

```bash
git clone https://github.com/gagangoswami0512/customer-segmentation.git
cd customer-segmentation
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Launch the dashboard

```bash
streamlit run app/app.py
```

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* Joblib

## Model Artifacts

| File                  | Purpose                  |
| --------------------- | ------------------------ |
| `kmeans_cseg.pkl`     | Trained K-Means model    |
| `standard_scaler.pkl` | Feature scaler           |
| `pca.pkl`             | PCA transformation model |

## Results

* Successfully segmented customers into **5 distinct groups**
* Achieved a **Silhouette Score of 0.617**
* Built an interactive dashboard capable of predicting customer segments from RFM values

## Future Improvements

* Compare K-Means with DBSCAN and Gaussian Mixture Models
* Add interactive PCA visualization using Plotly
* Deploy the dashboard on Streamlit Community Cloud
* Automate data ingestion for real-time customer segmentation

## Author

**Gagan Goswami**

* GitHub: https://github.com/gagangoswami0512
* LinkedIn: https://www.linkedin.com/in/gagan-goswami-1aa617330?utm_source=share_via&utm_content=profile&utm_medium=member_android
