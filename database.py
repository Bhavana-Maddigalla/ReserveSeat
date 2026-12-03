import sqlite3
def create_database():
    conn = sqlite3.connect("reserveseat.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS bookings(
    booking_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    seat_number INTEGER NOT NULL
    )
    """)
    conn.commit()
    conn.close()
create_database()
print("Database created successfully!")