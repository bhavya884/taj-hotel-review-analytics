import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="hotel_food",
    user="hotel",
    password="hotel123"
)

cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM taj_review_analysis")
print("Rows:", cur.fetchone()[0])

cur.execute("SELECT * FROM taj_review_analysis")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()