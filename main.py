"""Smart Expense Tracker (learning project). Python + SQLite.
Run:  python main.py          (interactive menu)
      python main.py --demo   (quick self-check with sample data)
"""
import sqlite3, sys
from datetime import date

DB = "expenses.db"

def connect():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS expenses(
      id INTEGER PRIMARY KEY, title TEXT, category TEXT,
      amount REAL, spent_on TEXT)""")
    return con

def add(con, title, category, amount):
    con.execute("INSERT INTO expenses(title,category,amount,spent_on) VALUES(?,?,?,?)",
                (title, category, amount, str(date.today()))); con.commit()

def summary(con):
    rows = con.execute("""SELECT category, SUM(amount) FROM expenses
                          GROUP BY category ORDER BY SUM(amount) DESC""").fetchall()
    total = con.execute("SELECT COALESCE(SUM(amount),0) FROM expenses").fetchone()[0]
    return rows, total

def demo(con):
    for t, c, a in [("Bus pass", "Travel", 500), ("Lunch", "Food", 150),
                    ("Notebook", "Study", 120), ("Recharge", "Bills", 299)]:
        add(con, t, c, a)
    rows, total = summary(con)
    for cat, amt in rows: print(f"{cat}: ₹{amt:.0f}")
    print(f"Total spent: ₹{total:.0f}")

def menu(con):
    while True:
        print("\n1 Add expense  2 View summary  3 Exit")
        c = input("Choice: ").strip()
        if c == "1":
            add(con, input("Title: "), input("Category: "), float(input("Amount ₹: ")))
        elif c == "2":
            rows, total = summary(con)
            for cat, amt in rows: print(f"{cat}: ₹{amt:.0f}")
            print(f"Total spent: ₹{total:.0f}")
        elif c == "3": break

if __name__ == "__main__":
    con = connect()
    demo(con) if "--demo" in sys.argv else menu(con)
