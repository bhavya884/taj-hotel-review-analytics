import streamlit as st
import pandas as pd
import psycopg2
import matplotlib.pyplot as plt

# Dashboard title
st.title("Taj Mumbai Review Analytics Dashboard")

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="hotel_food",
    user="hotel",
    password="hotel123"
)

# Read data from table
query = """
SELECT *
FROM taj_review_analysis
"""

df = pd.read_sql(query, conn)

# Show data
st.subheader("Review Analysis Data")
st.write(df)

# Sentiment Distribution Chart
st.subheader("Sentiment Distribution")

sentiment_counts = df["sentiment"].value_counts()

fig, ax = plt.subplots()
sentiment_counts.plot(kind="bar", ax=ax)

ax.set_title("Sentiment Distribution")
ax.set_xlabel("Sentiment")
ax.set_ylabel("Count")

st.pyplot(fig)

# Topic Distribution Chart
st.subheader("Topic Distribution")

topic_counts = df["topic"].value_counts()

fig2, ax2 = plt.subplots()
topic_counts.plot(kind="bar", ax=ax2)

ax2.set_title("Topic Distribution")
ax2.set_xlabel("Topic")
ax2.set_ylabel("Count")

st.pyplot(fig2)

# Close connection
conn.close()