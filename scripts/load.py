
import csv
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Read valid transactions
with open("data/valid_transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    transactions = list(reader)

# Connect to PostgreSQL
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cursor = conn.cursor()

# Insert transactions
for row in transactions:
    cursor.execute(
        """
        INSERT INTO banking_transactions
        (transaction_id, customer_id, amount, transaction_type, transaction_date)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (transaction_id) DO NOTHING
        """,
        (
            row["transaction_id"],
            row["customer_id"],
            row["amount"],
            row["transaction_type"],
            row["transaction_date"]
        )
    )

conn.commit()

print("Data loaded successfully!")
print("Total records:", len(transactions))

cursor.close()
conn.close()
