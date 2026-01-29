import  psycopg2
import os
import dotenv
from dotenv import load_dotenv

#Load our connection URL from .env file
load_dotenv()

try:
    #Get the connection URL from .env file
    DB_URL = os.getenv("DB_URL")
    conn = psycopg2.connect(DB_URL)

    #Ping Query
    query_sql = 'SELECT VERSION()'
    cursor = conn.cursor()
    cursor.execute(query_sql)
    print("Database version:", cursor.fetchone())
    

except Exception as e:
    print("Error loading environment variables:", e)
    exit(1)



#Create a Table Dummy Employee if not exists
create_table_sql = '''
    CREATE TABLE IF NOT EXISTS Dev_Emp (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) UNIQUE,
        age INT NOT NULL,
        salary DECIMAL(10, 2) NOT NULL,
        currency VARCHAR(10) NOT NULL
    )
'''

cursor.execute(create_table_sql)
conn.commit()

#Createa a simple list of dictionary with name, age, salary and currency
emp_list = [
    {"name": "John Doe", "age": 30, "salary": 50000, "currency": "USD"},
    {"name": "Jane Smith", "age": 25, "salary": 60000, "currency": "USD"},
    {"name": "John Doe", "age": 30, "salary": 50000, "currency": "USD"},
]



#Insert Dummy Data
for emp in emp_list:
    dml_query = '''
    INSERT INTO Dev_Emp (name, age, salary, currency) VALUES
    ( %s, %s, %s, %s)
    ON CONFLICT (name) DO NOTHING
''', (emp['name'], emp['age'], emp['salary'], emp['currency'])
cursor.execute(dml_query)
conn.commit()

