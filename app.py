from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "expense_tracker_secret"
expenses = []


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return "This is my Personal Expense Tracker Project!"

@app.route("/add-expense", methods=["POST"])
def add_expense():
    expense_name = request.form["expense_name"]
    amount = request.form['amount']
    category = request.form['category']
    expenses.append([expense_name, amount, category])
    print("expenses:", expenses)

    return redirect("/")

@app.route("/view-expenses")
def view_expenses():
    return render_template("view_expenses.html", expenses=expenses)

@app.route("/total")
def total_expenses():
    total = 0

    for expense in expenses:
        total += float(expense[1])

    return render_template("total.html", total=total, expenses=expenses)

@app.route("/search-expense", methods=["GET", "POST"])
def search_expense():
    if request.method == "POST":
        search_name = request.form["search_name"]

        for expense in expenses:
            if expense[0].lower() == search_name.lower():
                flash(f"Found: {expense[0]}, Amount: ₹{expense[1]}, Category: {expense[2]}")
                return redirect("/search-expense")

        flash("Expense not found!")
        return redirect("/search-expense")

    return render_template("search_expense.html")


@app.route("/update-expense", methods=["GET", "POST"])
def update_expense():
    if request.method == "POST":
        search_name = request.form["search_name"]
        new_amount = request.form["new_amount"]

        for expense in expenses:
            if expense[0].lower() == search_name.lower():
                expense[1] = new_amount
                flash("Expense updated successfully!")
                return redirect("/update-expense")

        flash("Expense not found!")
        return redirect("/update-expense")

    return render_template("update_expense.html")


@app.route("/delete-expense", methods=["GET", "POST"])
def delete_expense():
    if request.method == "POST":
        search_name = request.form["search_name"]

        for expense in expenses:
            if expense[0].lower() == search_name.lower():
                expenses.remove(expense)
                flash("Expense deleted successfully!")
                return redirect("/delete-expense")

        flash("Expense not found!")
        return redirect("/delete-expense")

    return render_template("delete_expense.html")

if __name__=='__main__':
    app.run(debug=True)


