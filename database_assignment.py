# Session 12 - SQLite Database Assignment
# This program creates and modifies a database using SQLite

import sqlite3

# -------------------------------
# CONNECT TO DATABASE
# -------------------------------
conn = sqlite3.connect("northwind.db")  # creates file
cursor = conn.cursor()

# -------------------------------
# CREATE TABLES
# -------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    position TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    price REAL
)
""")

conn.commit()

# -------------------------------
# MODIFY #1 → DISPLAY DATA
# -------------------------------
def display_data():
    print("\nCUSTOMERS:")
    for row in cursor.execute("SELECT * FROM customers"):
        print(row)

    print("\nEMPLOYEES:")
    for row in cursor.execute("SELECT * FROM employees"):
        print(row)

    print("\nPRODUCTS:")
    for row in cursor.execute("SELECT * FROM products"):
        print(row)


# -------------------------------
# MODIFY #2 → INSERT
# -------------------------------
def insert_data():
    table = input("Enter table (customers/employees/products): ")

    if table == "customers":
        name = input("Name: ")
        city = input("City: ")
        cursor.execute("INSERT INTO customers (name, city) VALUES (?, ?)", (name, city))

    elif table == "employees":
        name = input("Name: ")
        position = input("Position: ")
        cursor.execute("INSERT INTO employees (name, position) VALUES (?, ?)", (name, position))

    elif table == "products":
        name = input("Product Name: ")
        price = float(input("Price: "))
        cursor.execute("INSERT INTO products (product_name, price) VALUES (?, ?)", (name, price))

    conn.commit()
    print("Inserted successfully.")


# -------------------------------
# MODIFY #2 → UPDATE
# -------------------------------
def update_data():
    table = input("Enter table (customers/employees/products): ")

    if table == "customers":
        id = input("Customer ID: ")
        name = input("New Name: ")
        city = input("New City: ")
        cursor.execute("UPDATE customers SET name=?, city=? WHERE id=?", (name, city, id))

    elif table == "employees":
        id = input("Employee ID: ")
        name = input("New Name: ")
        position = input("New Position: ")
        cursor.execute("UPDATE employees SET name=?, position=? WHERE id=?", (name, position, id))

    elif table == "products":
        id = input("Product ID: ")
        name = input("New Name: ")
        price = float(input("New Price: "))
        cursor.execute("UPDATE products SET product_name=?, price=? WHERE id=?", (name, price, id))

    conn.commit()
    print("Updated successfully.")


# -------------------------------
# MODIFY #2 → DELETE
# -------------------------------
def delete_data():
    table = input("Enter table (customers/employees/products): ")

    if table == "customers":
        id = input("Customer ID: ")
        cursor.execute("DELETE FROM customers WHERE id=?", (id,))

    elif table == "employees":
        id = input("Employee ID: ")
        cursor.execute("DELETE FROM employees WHERE id=?", (id,))

    elif table == "products":
        id = input("Product ID: ")
        cursor.execute("DELETE FROM products WHERE id=?", (id,))

    conn.commit()
    print("Deleted successfully.")


# -------------------------------
# MODIFY #3 → MAIN PROGRAM
# -------------------------------
# This section controls the entire program using a menu

def main():
    while True:
        print("\nMENU")
        print("1. Display Data")
        print("2. Insert")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            display_data()

        elif choice == "2":
            insert_data()

        elif choice == "3":
            update_data()

        elif choice == "4":
            delete_data()

        elif choice == "5":
            break

        else:
            print("Invalid choice")

# Run program
main()

# Close database
conn.close()
