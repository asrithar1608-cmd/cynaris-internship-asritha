
import sqlite3
import pandas as pd

# Create an in-memory database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
""")

print("Sales table created successfully!")

# Insert sales records
cursor.executemany("""
INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)
""", [
    (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
    (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
    (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
    (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
    (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
    (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
    (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
    (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
    (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
    (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
    (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
    (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
])

conn.commit()

print("12 sales records inserted successfully!")


# Verify the inserted records
df = pd.read_sql("SELECT * FROM sales", conn)

print("\nSales Dataset:")
print(df)

print("\nTotal number of records:", len(df))

df = pd.read_sql("select product,region ,amount from sales",conn)
print("\n Specific column dataset:")
print(df)

df=pd.read_sql("select * from sales where amount>45000",conn)
print("\n Where clause :")
print(df)

df = pd.read_sql("select * from sales where region = 'South'AND amount>40000",conn)
print("\n and operator:")
print(df)

df = pd.read_sql("select * from sales where region = 'South' OR region = 'North'",conn)
print("\n or operator:")
print(df)


df = pd.read_sql("select * from sales where  not region = 'South'",conn)
print("\n not operator:")
print(df)

df = pd.read_sql("select * from sales where product LIKE 'L%' ",conn)
print("\n like operator:")
print(df)


df = pd.read_sql("SELECT * FROM sales WHERE product IN ('Laptop', 'Phone') ",conn)
print("\n in  operator:")
print(df)


df = pd.read_sql("SELECT * FROM sales WHERE amount BETWEEN 30000 and 90000 ",conn)
print("\n between  operator:")
print(df)


df = pd.read_sql("SELECT * FROM sales WHERE discount IS NULL ",conn)
print("\n null  operator:")
print(df)


# Export one result to CSV

result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

result.to_csv('north_sales.csv', index=False)

print("Exported to north_sales.csv")

# Export all 10 query results into separate CSV files

#queries = {
    #"query_01_all_sales": "SELECT * FROM sales",
    #"query_02_selected_columns": "SELECT product, region, amount FROM sales",
    #"query_03_amount_filter": "SELECT * FROM sales WHERE amount > 40000",
    #"query_04_and_filter": "SELECT * FROM sales WHERE region = 'North' AND amount > 40000",
    #"query_05_or_filter": "SELECT * FROM sales WHERE region = 'North' OR region = 'South'",
    #"query_06_not_filter": "SELECT * FROM sales WHERE NOT region = 'North'",
    #"query_07_like_filter": "SELECT * FROM sales WHERE product LIKE 'L%'",
    #"query_08_in_filter": "SELECT * FROM sales WHERE product IN ('Laptop', 'Phone')",
    #"query_09_between_filter": "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000",
    #"query_10_null_filter": "SELECT * FROM sales WHERE discount IS NULL"
#}

#for filename, sql in queries.items():
    #result = pd.read_sql(sql, conn)
    #result.to_csv(filename + ".csv", index=False)
    #print(filename + ".csv exported successfully")

#print("All 10 CSV files exported successfully!")
