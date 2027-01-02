from flask import Flask, render_template, request, redirect, flash
import sqlite3

import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

def get_db_connection():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            expense_name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


init_db()



@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return "This is my Personal Expense Tracker Project!"

@app.route("/add-expense", methods=["POST"])
def add_expense():
    expense_name = request.form["expense_name"].strip()
    amount = request.form["amount"].strip()
    category = request.form["category"].strip()

    if not expense_name or not category or not amount:
        flash("All fields are required!")
        return redirect("/")

    try:
        amount = float(amount)

        if amount <= 0:
            flash("Amount must be greater than zero!")
            return redirect("/")

    except ValueError:
        flash("Please enter a valid amount!")
        return redirect("/")

    conn = get_db_connection()

    conn.execute(
        "INSERT INTO expenses (expense_name, amount, category) VALUES (?, ?, ?)",
        (expense_name, amount, category)
    )

    conn.commit()
    conn.close()

    flash("Expense added successfully!")
    return redirect("/")

@app.route("/view-expenses")
def view_expenses():
    conn = get_db_connection()

    expenses = conn.execute(
        "SELECT expense_name, amount, category FROM expenses"
    ).fetchall()

    conn.close()

    return render_template("view_expenses.html", expenses=expenses)

@app.route("/total")
def total_expenses():
    conn = get_db_connection()

    expenses = conn.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    conn.close()

    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "total.html",
        total=total,
        expenses=expenses
    )

@app.route("/search-expense", methods=["GET", "POST"])
def search_expense():
    if request.method == "POST":
        search_name = request.form["search_name"].strip()
        if not search_name:
            flash("Please enter an expense name to search!")
            return redirect("/search-expense")


        conn = get_db_connection()

        expenses = conn.execute(
            "SELECT * FROM expenses WHERE LOWER(expense_name) = LOWER(?)",
            (search_name,)
        ).fetchall()

        conn.close()

        return render_template(
            "search_expense.html",
            expenses=expenses,
            search_name=search_name
        )

    return render_template("search_expense.html", expenses=None)

@app.route("/update-expense", methods=["GET", "POST"])
def update_expense():
    if request.method == "POST":
        expense_id = request.form["expense_id"]
        amount = request.form["new_amount"].strip()

        try:
            new_amount = float(amount)

            if new_amount <= 0:
                flash("Amount must be greater than zero!")
                return redirect("/update-expense")

        except ValueError:
            flash("Please enter a valid amount!")
            return redirect("/update-expense")

        conn = get_db_connection()

        cursor = conn.execute(
            "UPDATE expenses SET amount = ? WHERE id = ?",
            (new_amount, expense_id)
        )

        conn.commit()
        conn.close()

        if cursor.rowcount > 0:
            flash("Expense updated successfully!")
        else:
            flash("Expense not found!")

        return redirect("/update-expense")

    conn = get_db_connection()

    expenses = conn.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    conn.close()

    return render_template("update_expense.html", expenses=expenses)

@app.route("/delete-expense", methods=["GET", "POST"])
def delete_expense():
    conn = get_db_connection()

    if request.method == "POST":
        expense_id = request.form["expense_id"]

        cursor = conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        conn.commit()
        conn.close()

        if cursor.rowcount > 0:
            flash("Expense deleted successfully!")
        else:
            flash("Expense not found!")

        return redirect("/delete-expense")

    expenses = conn.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    conn.close()

    return render_template("delete_expense.html", expenses=expenses)

if __name__=='__main__':
    app.run(debug=True)


