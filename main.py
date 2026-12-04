
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "reserveseat123")

def get_db():
    conn = sqlite3.connect("reserveseat.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_database():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL,
            seat_number INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

create_database()

@app.route("/")
def home():
    conn = get_db()
    bookings = conn.execute(
        "SELECT * FROM bookings ORDER BY seat_number"
    ).fetchall()
    conn.close()
    return render_template("index.html", bookings=bookings)

@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name", "").strip()

    try:
        seat = int(request.form.get("seat", ""))
    except ValueError:
        flash("Invalid seat number!")
        return redirect(url_for("home"))

    if not name or seat < 1 or seat > 10:
        flash("Enter a valid name and seat number!")
        return redirect(url_for("home"))

    conn = get_db()
    existing = conn.execute(
        "SELECT * FROM bookings WHERE seat_number = ?", (seat,)
    ).fetchone()

    if existing:
        flash("Seat already booked!")
    else:
        conn.execute(
            "INSERT INTO bookings VALUES (?, ?, ?)",
            (1000 + seat, name, seat)
        )
        conn.commit()
        flash(f"Booking successful! Your ID is {1000 + seat}")

    conn.close()
    return redirect(url_for("home"))

@app.route("/cancel", methods=["POST"])
def cancel():
    try:
        bid = int(request.form.get("booking_id", ""))
    except ValueError:
        flash("Invalid Booking ID!")
        return redirect(url_for("home"))

    conn = get_db()
    cursor = conn.execute(
        "DELETE FROM bookings WHERE booking_id = ?", (bid,)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount:
        flash("Booking cancelled successfully!")
    else:
        flash("Booking ID not found!")

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run()

