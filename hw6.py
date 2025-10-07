import sqlite3

conn = sqlite3.connect("Library.db")
cursor = conn.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER,
    available BOOLEAN
)
""")
conn.commit()


def add_book(title, author, year, available=True):
    cursor.execute(
        "INSERT INTO books (title, author, year, available) VALUES (?, ?, ?, ?)",
        (title, author, year, available)
    )
    conn.commit()

def get_books():
    cursor.execute("SELECT * FROM books")
    return cursor.fetchall()

def update_book(book_id, available):
    cursor.execute("UPDATE books SET available = ? WHERE id = ?", (available, book_id))
    conn.commit()

def delete_book(book_id):
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()


add_book("Гарри Поттер", "Дж. К. Роулинг", 1997)
add_book("Война и мир", "Лев Толстой", 1869, available=False)
add_book("Анна Каренина", "Лев Толстой", 1878)
add_book("Преступление и наказание", "Фёдор Достоевский", 1866)


print("Все книги:")
for book in get_books():
    print(book)


update_book(1, False)
print("После обновления статуса: ")
for book in get_books():
    print(book)


delete_book(2)
print("После удаления книги: ")
for book in get_books():
    print(book)


author_name = "Лев Толстой"
print(f"Книги автора {author_name}:")
cursor.execute("""
SELECT title, year, available
FROM books
WHERE author = ?
""", (author_name,))

for row in cursor.fetchall():
    print(row)


year = 1866
print(f"Книги за {year} год:")
cursor.execute("""
SELECT title, author, available
FROM books
WHERE year = ?
""", (year,))

for row in cursor.fetchall():
    print(row)


book_id_issue = 3
update_book(book_id_issue, False)
print(f"После выдачи книги с id={book_id_issue}:")

for book in get_books():
    print(book)


conn.close()


 