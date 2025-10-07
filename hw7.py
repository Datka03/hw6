import sqlite3

conn = sqlite3.connect("Electronics.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Customers(
    id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Products(
    id INTEGER PRIMARY KEY,
    name TEXT,
    price  REAL,
    category TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Orders(
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(customer_id) REFERENCES Customers(id),
    FOREIGN KEY(product_id) REFERENCES Products(id)
)
""")

conn.commit()

cur.executemany("INSERT OR IGNORE INTO Customers(name, city) VALUES (?, ?)", [
    ("Иван Иванов", "Москва"),
    ("Мария Петровна","Санкт-Петербург"),
    ("Александр Михаилович","Екатеринбург"),
    ("Юлдашева Анна", "Новосибирск"),
    ("Лоуренсу Грегори", "Владивосток")
])

cur.executemany("INSERT OR IGNORE INTO Products(name, price, category) VALUES (?, ?, ?)", [
    ("Ноутбук", 50000, "Компьютеры"),
    ("Смартфон", 30000, "Телефоны"),
    ("Наушники", 5000, "Аксессуары"),
    ("Планшет", 25000, "Компьютеры"),
    ("Монитор", 12000, "Компьютеры"),
    ("Клавиатура", 3000, "Аксессуары")
])

cur.executemany("INSERT OR IGNORE INTO Orders(customer_id, product_id, quantity) VALUES (?, ?, ?)", [
    (1, 1, 1),  
    (1, 3, 2),  
    (1, 6, 1),  
    (2, 2, 1),  
    (2, 4, 1),  
    (2, 5, 2) 
])
conn.commit()

def orders_count():
    cur.execute("""
        SELECT Customers.name, COUNT(Orders.id)
        FROM Orders
        JOIN Customers ON Orders.customer_id = Customers.id
        GROUP BY Customers.id
    """)
    return cur.fetchall()


def total_spent():
    cur.execute("""
        SELECT Customers.name, SUM(Products.price * Orders.quantity) AS total_spent
        FROM Orders
        JOIN Customers ON Orders.customer_id = Customers.id
        JOIN Products ON Orders.product_id = Products.id
        GROUP BY Customers.id
    """)
    return cur.fetchall()

def top_customer():
    cur.execute("""
        SELECT Customers.name, SUM(Products.price * Orders.quantity) AS total_spent
        FROM Orders
        JOIN Customers ON Orders.customer_id = Customers.id
        JOIN Products ON Orders.product_id = Products.id
        GROUP BY Customers.id
        ORDER BY total_spent DESC
        LIMIT 1
    """)
    return cur.fetchone()

def avg_price_category():
    cur.execute("""
        SELECT category, AVG(price) AS average_price
        FROM Products
        GROUP BY category
    """)
    return cur.fetchall()

cur.execute("DROP VIEW IF EXISTS  CustomerOrdersView")
cur.execute("""
CREATE VIEW CustomerOrdersView AS
SELECT
    Customers.name AS customer_name,
    Products.name AS product_name,
    Orders.quantity AS quantity,
    Products.price AS price,
    (Products.price * Orders.quantity) AS total
FROM Orders
JOIN Customers ON Orders.customer_id = Customers.id
JOIN Products ON Orders.product_id = Products.id
""")

conn.commit()


def show_orders_view():
    cur.execute("SELECT * FROM CustomerOrdersView")
    return cur.fetchall()


test = [
    ("Заказы каждого покупателя:", orders_count),
    ("Общая сумма заказов:", total_spent),
    ("Самый крупный покупатель:", top_customer),
    ("Средняя цена по категориям:", avg_price_category),
    ("Данные из представления:", show_orders_view)
]


def display_result(title, result):
    print(title)  
    try:
        for row in result:  
            print(row)
    except TypeError:  
        print(result)
    print()  


tests = [
    ("Заказы каждого покупателя:", orders_count),
    ("Общая сумма заказов:", total_spent),
    ("Самый крупный покупатель:", top_customer),
    ("Средняя цена по категориям:", avg_price_category),
    ("Данные из представления:", show_orders_view)
]


for title, func in tests:
    display_result(title, func())

