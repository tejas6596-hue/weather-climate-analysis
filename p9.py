
import sqlite3

try:
    import mysql.connector
except ImportError:
    mysql = None


def connect_database(choice):
    if choice == "1":
        con = sqlite3.connect("weather_climate.db")
        return con, "?"

    if mysql is None:
        print("Install mysql-connector-python first")
        return None, None

    host = input("Enter MySQL host: ")
    user = input("Enter MySQL username: ")
    password = input("Enter MySQL password: ")

    con = mysql.connector.connect(
        host=host,
        user=user,
        password=password
    )

    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS weather_climate_db")
    cur.close()
    con.close()

    con = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database="weather_climate_db"
    )

    return con, "%s"


def create_table(cur, choice):
    if choice == "1":
        cur.execute("""
            CREATE TABLE IF NOT EXISTS weather_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT,
                date TEXT,
                temperature REAL,
                humidity REAL,
                rainfall REAL,
                condition TEXT
            )
        """)
    else:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS weather_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                city VARCHAR(50),
                date DATE,
                temperature FLOAT,
                humidity FLOAT,
                rainfall FLOAT,
                condition_text VARCHAR(50)
            )
        """)


def insert_record(cur, mark):
    city = input("Enter city: ")
    date = input("Enter date (YYYY-MM-DD): ")
    temperature = float(input("Enter temperature: "))
    humidity = float(input("Enter humidity: "))
    rainfall = float(input("Enter rainfall: "))
    condition = input("Enter weather condition: ")

    query = f"""
        INSERT INTO weather_records
        (city, date, temperature, humidity, rainfall, { 'condition' if mark == '?' else 'condition_text' })
        VALUES ({mark}, {mark}, {mark}, {mark}, {mark}, {mark})
    """

    cur.execute(query, (city, date, temperature, humidity, rainfall, condition))
    print("Record inserted successfully")


def display_records(cur):
    cur.execute("SELECT * FROM weather_records")
    rows = cur.fetchall()

    print("\nWeather Records:")
    for row in rows:
        print(row)

    if not rows:
        print("No records found")


def search_record(cur, mark):
    city = input("Enter city to search: ")

    cur.execute(
        f"SELECT * FROM weather_records WHERE city = {mark}",
        (city,)
    )

    rows = cur.fetchall()

    for row in rows:
        print(row)

    if not rows:
        print("No records found")


def update_record(cur, mark):
    record_id = int(input("Enter record ID to update: "))
    temperature = float(input("Enter new temperature: "))
    humidity = float(input("Enter new humidity: "))
    rainfall = float(input("Enter new rainfall: "))

    cur.execute(
        f"""
        UPDATE weather_records
        SET temperature = {mark},
            humidity = {mark},
            rainfall = {mark}
        WHERE id = {mark}
        """,
        (temperature, humidity, rainfall, record_id)
    )

    if cur.rowcount > 0:
        print("Record updated successfully")
    else:
        print("Record ID not found")


def delete_record(cur, mark):
    record_id = int(input("Enter record ID to delete: "))

    cur.execute(
        f"DELETE FROM weather_records WHERE id = {mark}",
        (record_id,)
    )

    if cur.rowcount > 0:
        print("Record deleted successfully")
    else:
        print("Record ID not found")


def main():
    print("WEATHER PATTERN AND CLIMATE ANALYSIS")
    print("1. SQLite")
    print("2. MySQL")

    choice = input("Choose database: ")

    if choice not in ["1", "2"]:
        print("Invalid choice")
        return

    con = None
    cur = None

    try:
        con, mark = connect_database(choice)

        if con is None:
            return

        cur = con.cursor()
        create_table(cur, choice)
        con.commit()

        print("Database connected successfully")

        while True:
            print("\n1. Insert Record")
            print("2. Display All Records")
            print("3. Search Record")
            print("4. Update Record")
            print("5. Delete Record")
            print("0. Exit")

            option = input("Enter your choice: ")

            try:
                if option == "1":
                    insert_record(cur, mark)
                    con.commit()

                elif option == "2":
                    display_records(cur)

                elif option == "3":
                    search_record(cur, mark)

                elif option == "4":
                    update_record(cur, mark)
                    con.commit()

                elif option == "5":
                    delete_record(cur, mark)
                    con.commit()

                elif option == "0":
                    print("Exiting program")
                    break

                else:
                    print("Invalid option")

            except Exception as e:
                con.rollback()
                print("Error:", e)

    except Exception as e:
        print("Database connection error:", e)

    finally:
        if cur is not None:
            cur.close()

        if con is not None:
            con.close()

        print("Database connection closed")


if __name__ == "__main__":
    main()
