from flask import Flask, render_template, request, redirect
from datetime import date
import sqlite3

app = Flask(__name__)

# ---------------- HOME ----------------

@app.route("/")
def splash():
    return render_template("splash.html")


@app.route("/login")
def choose():
    return render_template("choose.html")


@app.route("/admin-login")
def admin_login():
    return render_template("admin.html")


@app.route("/customer-login")
def customer_login():
    return render_template("customer_login.html")


@app.route("/admin-dashboard")
def admin_dashboard():
    return render_template("admin.html")


# ---------------- ADD CUSTOMER ----------------

@app.route("/add-customer", methods=["GET", "POST"])
def add_customer():

    if request.method == "POST":

        name = request.form["name"]
        phone = request.form["phone"]
        address = request.form["address"]
        price = request.form["price"]
        pin = request.form["pin"]

        conn = sqlite3.connect("water.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO customers (name, phone, address, price, pin) VALUES (?, ?, ?, ?, ?)",
            (name, phone, address, price, pin)
        )

        conn.commit()
        conn.close()

        return redirect("/admin-dashboard")

    return render_template("add_customer.html")


# ---------------- CUSTOMERS ----------------

@app.route("/customers")
def customers():

    conn = sqlite3.connect("water.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()

    total_customers = len(customers)

    conn.close()

    return render_template(
        "customers.html",
        customers=customers,
        total_customers=total_customers
    )


# ---------------- CUSTOMER DASHBOARD ----------------

@app.route("/customer/<int:id>")
def customer_dashboard(id):

    conn = sqlite3.connect("water.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers WHERE id=?", (id,))
    customer = cursor.fetchone()

    cursor.execute(
        "SELECT COALESCE(SUM(change_amount),0) FROM transactions WHERE customer_id=?",
        (id,)
    )
    total_jars = cursor.fetchone()[0]

    bill = total_jars * customer[4]

    conn.close()

    return render_template(
        "customer_dashboard.html",
        customer=customer,
        total_jars=total_jars,
        bill=bill
    )


# ---------------- ADD JAR ----------------

@app.route("/add-jar/<int:id>", methods=["POST"])
def add_jar(id):

    conn = sqlite3.connect("water.db")
    cursor = conn.cursor()

    today = date.today().isoformat()

    cursor.execute(
        "INSERT INTO transactions (customer_id, date, change_amount) VALUES (?, ?, ?)",
        (id, today, 1)
    )

    conn.commit()
    conn.close()

    return redirect(f"/customer/{id}")


# ---------------- REMOVE JAR ----------------

@app.route("/remove-jar/<int:id>", methods=["POST"])
def remove_jar(id):

    conn = sqlite3.connect("water.db")
    cursor = conn.cursor()

    today = date.today().isoformat()

    cursor.execute(
        "INSERT INTO transactions (customer_id, date, change_amount) VALUES (?, ?, ?)",
        (id, today, -1)
    )

    conn.commit()
    conn.close()

    return redirect(f"/customer/{id}")


# ---------------- HISTORY ----------------

@app.route("/history/<int:id>")
def history(id):

    conn = sqlite3.connect("water.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT date, change_amount FROM transactions WHERE customer_id=? ORDER BY id DESC",
        (id,)
    )

    history = cursor.fetchall()

    cursor.execute("SELECT name FROM customers WHERE id=?", (id,))
    customer = cursor.fetchone()

    conn.close()

    return render_template(
        "history.html",
        history=history,
        customer=customer
    )


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)