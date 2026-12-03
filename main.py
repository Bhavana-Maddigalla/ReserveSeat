import sqlite3
conn=sqlite3.connect("reserveseat.db")
cursor=conn.cursor()
while True:
    print("\n---ReserveSeat---")
    print("1.Book Seat")
    print("2.View Bookings")
    print("3.Cancel Booking")
    print("4.Exit")
    choice=input("Enter your choice: ")
    if choice == "1":
        while True:
            name=input("Enter your name: ").strip()
            if name:
                break
            else:
                print("Name cannot be empty!")
        while True:
            try:
                seat=int(input("Enter seat number (1-10): "))
                if 1<=seat<=10:
                    break
                else:
                    print("Enter seat between 1 and 10!")
            except ValueError:
                print("Please enter a valid number!")
        booking_id=1000+seat
        try:
            cursor.execute(
               "INSERT INTO bookings VALUES(?,?,?)",(booking_id,name,seat)
            )   
            conn.commit()
            print("\n---Booking Confirmation---")
            print("Booking Successful!")
            print("Booking ID:",booking_id)
            print("Customer Name:",name)
            print("Seat Number:",seat)
            print("Status:Confirmed")
            print("Thank you for booking with ReserveSeat!")
        except sqlite3.IntegrityError:
            print("Seat already booked!")
    elif choice == "2":
        cursor.execute("SELECT*FROM bookings")
        records = cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("No bookings found!")
    elif choice == "3":
        bid = int(input("Enter Booking ID: "))
        cursor.execute(
            "DELETE FROM bookings WHERE booking_id = ?",(bid,)
        )
        conn.commit()
        if cursor.rowcount>0:
            print("Booking Cancelled!")
        else:
            print("Booking ID not found!")
    elif choice == "4":
        conn.close()
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
