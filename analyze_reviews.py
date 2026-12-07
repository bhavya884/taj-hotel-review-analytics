from dotenv import load_dotenv
from groq import Groq
import os
import psycopg2
import re

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="hotel_food",
    user="hotel",
    password="hotel123"
)

cur = conn.cursor()

# Get reviews from database
cur.execute("""
SELECT id, review_text
FROM taj_reviews
""")

reviews = cur.fetchall()

print("Reviews found:", len(reviews))

# Analyze each review
for review_id, review_text in reviews:

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {
                "role": "user",
                "content": f"""
Analyze this hotel review.

Review:
{review_text}

Return exactly in this format:

Sentiment: <Positive/Negative/Neutral>
Topic: <main topic>
Summary: <short summary>
"""
            }
        ]
    )

    result = response.choices[0].message.content

    print(f"\nReview ID: {review_id}")
    print(result)

    # Extract fields
    sentiment = re.search(r"Sentiment:\s*(.*)", result)
    topic = re.search(r"Topic:\s*(.*)", result)
    summary = re.search(r"Summary:\s*(.*)", result)

    sentiment = sentiment.group(1) if sentiment else ""
    topic = topic.group(1) if topic else ""
    summary = summary.group(1) if summary else ""

    # Save to PostgreSQL
    cur.execute(
        """
        INSERT INTO taj_review_analysis
        (review_id, sentiment, topic, summary)
        VALUES (%s, %s, %s, %s)
        """,
        (review_id, sentiment, topic, summary)
    )

    conn.commit()

# Close connections
cur.close()
conn.close()