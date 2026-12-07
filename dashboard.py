import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Taj Mumbai Review Analytics Dashboard")

# Read CSV file
df = pd.read_csv("taj_review_analysis.csv")

st.subheader("Review Analysis Data")
st.write(df)

# Sentiment Chart
st.subheader("Sentiment Distribution")

sentiment_counts = df["sentiment"].value_counts()

fig, ax = plt.subplots()
sentiment_counts.plot(kind="bar", ax=ax)

ax.set_title("Sentiment Distribution")
ax.set_xlabel("Sentiment")
ax.set_ylabel("Count")

st.pyplot(fig)

# Topic Chart
st.subheader("Topic Distribution")

topic_counts = df["topic"].value_counts()

fig2, ax2 = plt.subplots()
topic_counts.plot(kind="bar", ax=ax2)

ax2.set_title("Topic Distribution")
ax2.set_xlabel("Topic")
ax2.set_ylabel("Count")

st.pyplot(fig2)