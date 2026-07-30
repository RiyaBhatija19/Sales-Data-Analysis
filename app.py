import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Global style (blue theme, light background)
sns.set_style("whitegrid")
sns.set_palette("Blues")
plt.style.use("default")

# Header
st.markdown("<h1 style='text-align:center;color:#1c83e1;'>💼 Sales Analysis Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:grey;'>Turning data into business decisions</p>", unsafe_allow_html=True)

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Sales", f"${df['Sales'].sum():,.0f}")
col2.metric("📈 Total Profit", f"${df['Profit'].sum():,.0f}")
col3.metric("🎯 Avg Discount", f"{df['Discount'].mean()*100:.1f}%")

st.markdown("---")  # separator

# --- Charts ---
# Profit by Region
fig3, ax3 = plt.subplots()
df.groupby('Region')['Profit'].sum().plot(kind='bar', ax=ax3, color='#1c83e1')
ax3.set_title('Profit Vs Region')
ax3.set_xlabel('Region')
ax3.set_ylabel('Profit')

# Discount vs Profit (filtered by region)
selected_region = st.sidebar.selectbox("Select Region", df['Region'].unique())
filtered_df = df[df['Region'] == selected_region]
fig, ax = plt.subplots()
ax.scatter(filtered_df['Discount'], filtered_df['Profit'], color='#0068c9')
ax.set_title(f'Discount vs Profit ({selected_region})')
ax.set_xlabel('Discount')
ax.set_ylabel('Profit')

# Heatmap: Profit by Region & Category
pivot = df.pivot_table(values='Profit', index='Region', columns='Category', aggfunc='sum')
fig2, ax2 = plt.subplots()
sns.heatmap(pivot, annot=True, cmap='Blues', ax=ax2)

# Layout with columns
col1, col2 = st.columns(2)
with col1:
    st.subheader("📈 Profit by Region")
    st.pyplot(fig3)
with col2:
    st.subheader("💸 Discount vs Profit")
    st.pyplot(fig)

# Heatmap below
st.subheader("🌍 Profit by Region & Category")
st.pyplot(fig2)

st.markdown("---")

# Insights
st.markdown("### 💡 Key Findings")
st.success("✅ Central region's Furniture category shows a loss due to high discounts (30–60%).")
st.info("💡 West region consistently outperforms others in profitability.")
st.warning("⚠️ High discount levels (>50%) are strongly associated with losses.")

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:grey;'>Created by Riya Bhatija | Data Science Portfolio Project</p>", unsafe_allow_html=True)

