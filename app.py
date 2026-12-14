%%writefile app.py
import streamlit as st
import pandas as pd

# Set up page configurations
st.set_page_config(page_title="E-Commerce Analytics Hub", layout="wide")

st.title("📊 E-Commerce Price Tracker & Product Search Hub")
st.markdown("An interactive operational dashboard engineered to monitor catalog wholesale costs, track retail pricing fluctuations, and automatically audit product profit margins.")

# Fixed Corporate Database (Simulating localized inventory metrics with concrete arrays)
data = {
    "SKU ID": [1001, 1002, 1003, 1004, 1005, 1006],
    "Product Name": ["Pro Wireless Headphones", "Ultra-wide Gaming Monitor", "Ergonomic Office Chair", "Mechanical Gaming Keyboard", "Smart Fitness Watch", "USB-C Hub Multiport"],
    "Category": ["Electronics", "Electronics", "Furniture", "Electronics", "Wearables", "Accessories"],
    "Wholesale Cost ($)": [45.0, 120.0, 75.0, 30.0, 50.0, 15.0],
    "Retail Price ($)": [89.0, 249.0, 149.0, 69.0, 99.0, 35.0],
    "Current Stock": [12, 5, 25, 0, 40, 8]
}
df = pd.DataFrame(data)

# Algorithmic Data Computations (The Business System Logic)
df["Gross Profit ($)"] = df["Retail Price ($)"] - df["Wholesale Cost ($)"]
df["Stock Alert State"] = df["Current Stock"].apply(lambda x: "Out of Stock" if x == 0 else ("Low Stock Warning" if x <= 10 else "Optimal Stock"))

# --- Sidebar Alphanumeric Search Filters ---
st.sidebar.header("🔍 Directory Queries")
search_query = st.sidebar.text_input("Query Product String", "")
selected_category = st.sidebar.selectbox("Sort Category Cluster", ["All Categories"] + list(df["Category"].unique()))

# Processing localized filtering loops
filtered_df = df.copy()
if search_query:
    filtered_df = filtered_df[filtered_df["Product Name"].str.contains(search_query, case=False)]
if selected_category != "All Categories":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

# --- Executive Visual Dashboard KPIs ---
col1, col2, col3 = st.columns(3)
col1.metric("Total Projected Catalog Assets", f"${df['Retail Price ($)'].sum():,}")
col2.metric("Average System Profit Margin", f"${round(df['Gross Profit ($)'].mean(), 2)}")
col3.metric("Critical Supply-Chain Shortages", len(df[df["Current Stock"] <= 10]))

st.markdown("---")
st.subheader("📦 Inventory Ledger Directory")
st.dataframe(filtered_df, use_container_width=True)

st.markdown("---")
st.subheader("📉 Financial Discrepancy & Profitability Layout")
st.bar_chart(filtered_df.set_index("Product Name")[["Wholesale Cost ($)", "Retail Price ($)", "Gross Profit ($)"]])
