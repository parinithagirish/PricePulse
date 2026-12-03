import streamlit as st
import pandas as pd

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Price Pulse",
    page_icon="💰",
    layout="wide"
)

# SAMPLE PRODUCT DATA
data = {
    "Product": [
        "Laptop",
        "Smartphone",
        "Headphones",
        "Smartwatch",
        "Tablet"
    ],
    "Amazon Price": [54000, 25000, 2500, 5000, 18000],
    "Flipkart Price": [53000, 24000, 2700, 4800, 17500]
}

# STORE DATA
if "price_data" not in st.session_state:
    st.session_state.price_data = pd.DataFrame(data)

df = st.session_state.price_data

# CUSTOM STYLING
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}
.title {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 30px;
    border-radius: 15px;
    color: white;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="title">
    <h1>PRICE PULSE</h1>
    <h3>Smart Product Price Comparison</h3>
    <p>Compare prices. Discover better deals. Save money.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# PRODUCT SELECTION
st.subheader("🔍 Compare Product Prices")

selected_product = st.selectbox(
    "Select a product",
    df["Product"].tolist()
)

row = df[df["Product"] == selected_product].iloc[0]

col1, col2 = st.columns(2)

with col1:
    amazon_price = st.number_input(
        "Amazon Price (₹)",
        min_value=1,
        value=int(row["Amazon Price"]),
        step=100,
        key=f"amazon_{selected_product}"
    )

with col2:
    flipkart_price = st.number_input(
        "Flipkart Price (₹)",
        min_value=1,
        value=int(row["Flipkart Price"]),
        step=100,
        key=f"flipkart_{selected_product}"
    )

# UPDATE AND COMPARE
if st.button("Compare Prices", type="primary"):

    df.loc[
        df["Product"] == selected_product,
        "Amazon Price"
    ] = amazon_price

    df.loc[
        df["Product"] == selected_product,
        "Flipkart Price"
    ] = flipkart_price

    st.session_state.price_data = df

    st.success("Prices updated successfully!")

# CALCULATE RESULTS
df["Price Difference"] = abs(
    df["Amazon Price"] - df["Flipkart Price"]
)

df["Cheapest Platform"] = df.apply(
    lambda row:
    "Amazon" if row["Amazon Price"] < row["Flipkart Price"]
    else "Flipkart" if row["Flipkart Price"] < row["Amazon Price"]
    else "Same Price",
    axis=1
)

# CURRENT PRODUCT RESULT
row = df[df["Product"] == selected_product].iloc[0]

st.divider()
st.subheader("🏆 Comparison Result")

c1, c2, c3 = st.columns(3)

c1.metric("Amazon", f"₹{int(row['Amazon Price']):,}")
c2.metric("Flipkart", f"₹{int(row['Flipkart Price']):,}")
c3.metric("Potential Savings", f"₹{int(row['Price Difference']):,}")

if row["Cheapest Platform"] == "Same Price":
    st.info("Both platforms offer the same price.")
else:
    st.success(
        f"Best Deal: Buy from {row['Cheapest Platform']}!"
    )

# CURRENT PRODUCT GRAPH
st.subheader("📊 Price Comparison Graph")

chart_data = pd.DataFrame({
    "Platform": ["Amazon", "Flipkart"],
    "Price": [
        row["Amazon Price"],
        row["Flipkart Price"]
    ]
})

st.bar_chart(chart_data.set_index("Platform"))

# ANALYTICS
st.divider()
st.subheader("📈 Price Pulse Analytics")

a, b, c, d = st.columns(4)

a.metric("Total Products", len(df))

b.metric(
    "Amazon Wins",
    (df["Cheapest Platform"] == "Amazon").sum()
)

c.metric(
    "Flipkart Wins",
    (df["Cheapest Platform"] == "Flipkart").sum()
)

d.metric(
    "Total Potential Savings",
    f"₹{int(df['Price Difference'].sum()):,}"
)

# PRODUCT OVERVIEW
st.divider()
st.subheader("📋 Product Overview")

display_df = df.copy()

display_df.columns = [
    "Product",
    "Amazon (₹)",
    "Flipkart (₹)",
    "Savings (₹)",
    "Best Platform"
]

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# BEST DEAL
st.divider()
st.subheader("🏆 Best Deal")

best_deal = df.loc[df["Price Difference"].idxmax()]

st.success(
    f"{best_deal['Product']} - Buy from "
    f"{best_deal['Cheapest Platform']} and save "
    f"₹{int(best_deal['Price Difference']):,}"
)

# PLATFORM PERFORMANCE
st.subheader("📊 Platform Performance")

wins = pd.DataFrame({
    "Platform": ["Amazon", "Flipkart"],
    "Products with Lowest Price": [
        (df["Cheapest Platform"] == "Amazon").sum(),
        (df["Cheapest Platform"] == "Flipkart").sum()
    ]
})

st.bar_chart(wins.set_index("Platform"))

# CSV DOWNLOAD
st.divider()
st.subheader("📥 Download Report")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Price Pulse Report",
    data=csv,
    file_name="Price_Pulse_Report.csv",
    mime="text/csv"
)

# FOOTER
st.divider()

st.caption(
    "Price Pulse | Developed by Parinitha G. | "
    "Sample demonstration prices, not live market prices."
)