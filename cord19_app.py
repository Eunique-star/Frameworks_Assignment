import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re

# ----------------------------
# Helper Functions
# ----------------------------

def clean_text(text):
    """Clean text by removing non-alphabetic characters and making lowercase"""
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text

# ----------------------------
# Load and Prepare Data
# ----------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv")

    # Clean & prepare dataset
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    df["journal"].fillna("Unknown", inplace=True)

    if "abstract" in df.columns:
        df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(str(x).split()))
    else:
        df["abstract_word_count"] = 0

    return df

df = load_data()

# ----------------------------
# Streamlit Layout
# ----------------------------

st.title("📊 CORD-19 Data Explorer")
st.write("An interactive exploration of COVID-19 research papers from the CORD-19 dataset.")

# Year range filter
min_year = int(df["year"].min())
max_year = int(df["year"].max())
year_range = st.slider("Select publication year range:", min_year, max_year, (min_year, max_year))

# Filtered data
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Show sample data
st.subheader("🔍 Sample of Data")
st.write(filtered.head())

# ----------------------------
# Visualizations
# ----------------------------

# 1. Publications over time
st.subheader("📈 Publications Over Time")
papers_by_year = filtered["year"].value_counts().sort_index()
st.line_chart(papers_by_year)

# 2. Top journals
st.subheader("📊 Top Journals Publishing COVID-19 Research")
top_journals = filtered["journal"].value_counts().head(10)
st.bar_chart(top_journals)

# 3. Word cloud of paper titles
st.subheader("☁️ Word Cloud of Titles")
titles = filtered["title"].dropna().apply(clean_text)
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(" ".join(titles))
plt.figure(figsize=(12,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
st.pyplot(plt)

# 4. Distribution of papers by source
if "source_x" in filtered.columns:
    st.subheader("📰 Distribution of Paper Counts by Source")
    source_counts = filtered["source_x"].value_counts().head(10)
    st.bar_chart(source_counts)

