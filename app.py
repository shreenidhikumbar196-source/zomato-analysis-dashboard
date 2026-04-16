import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Zomato Dashboard", layout="wide")

# Title
st.title("🍽️ Zomato Restaurant Analysis Dashboard")
st.markdown("Analyze restaurant trends, ratings, and cuisines across cities.")

# Load data
df = pd.read_csv("zomato.csv", encoding='latin1')

# ----------------------------
# Data Cleaning
# ----------------------------
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

if 'rate' in df.columns:
    df['rate'] = df['rate'].astype(str).str.replace('/5', '')
    df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("🔍 Filters")

if 'city' in df.columns:
    city = st.sidebar.selectbox("Select City", sorted(df['city'].unique()))
    df = df[df['city'] == city]

# ----------------------------
# KPIs (Top Metrics)
# ----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Restaurants", len(df))
col2.metric("Average Rating", round(df['rate'].mean(), 2) if 'rate' in df.columns else "N/A")
col3.metric("Unique Cuisines", df['cuisines'].nunique() if 'cuisines' in df.columns else "N/A")

st.markdown("---")

# ----------------------------
# Charts Row 1
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    if 'cuisines' in df.columns:
        st.subheader("🍜 Top Cuisines")
        cuisine_counts = df['cuisines'].value_counts().head(10)

        fig, ax = plt.subplots()
        cuisine_counts.plot(kind='bar', ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

with col2:
    if 'rate' in df.columns:
        st.subheader("⭐ Ratings Distribution")

        fig, ax = plt.subplots()
        sns.histplot(df['rate'], bins=20, ax=ax)
        st.pyplot(fig)

# ----------------------------
# Charts Row 2
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    if 'rate' in df.columns and 'name' in df.columns:
        st.subheader("🏆 Top Rated Restaurants")
        top_restaurants = df.sort_values(by='rate', ascending=False).head(10)
        st.dataframe(top_restaurants[['name', 'rate']])

with col2:
    if 'city' in df.columns and 'rate' in df.columns:
        st.subheader("📊 Avg Rating by City")

        avg_rating = df.groupby('city')['rate'].mean().sort_values(ascending=False).head(10)

        fig, ax = plt.subplots()
        avg_rating.plot(kind='bar', ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)