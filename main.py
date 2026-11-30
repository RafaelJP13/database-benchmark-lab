import mysql.connector
from faker import Faker

fake = Faker()

connection = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root123",
    database="my_database"
)

cursor = connection.cursor()

query = """
INSERT INTO customers (name, email, age, city)
VALUES (%s, %s, %s, %s)
"""

batch_size = 1000
total_records = 100000

for batch in range(total_records // batch_size):
    data = [
        (
            fake.name(),
            fake.unique.email(),
            fake.random_int(min=18, max=80),
            fake.city()
        )
        for _ in range(batch_size)
    ]

    cursor.executemany(query, data)
    connection.commit()

cursor.close()
connection.close()