from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

CSV_FILE = "expenses.csv"


def get_expenses():
    expenses = []

    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) >= 3:
                    expenses.append(row)

    return expenses


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["expense_name"]
        amount = request.form["amount"]
        person = request.form["person"]

        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([name, amount, person])

        return redirect("/")

    expenses = get_expenses()
    total = sum(float(row[1]) for row in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True)