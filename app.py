import sqlite3
import streamlit as st

try:
    import mysql.connector
except ImportError:
    mysql = None

st.set_page_config(page_title="Weather Pattern and Climate Analysis", page_icon="🌦️", layout="wide")
st.title("🌦️ Weather Pattern and Climate Analysis")
st.write("Manage weather records using SQLite or MySQL.")

st.sidebar.header("Database Settings")
database = st.sidebar.selectbox("Choose database", ["SQLite", "MySQL"])

if database == "SQLite":
    db_file = st.sidebar.text_input("SQLite database file", "weather_climate.db")
    mysql_settings = None
else:
    db_file = None
    host = st.sidebar.text_input("MySQL host", "localhost")
    username = st.sidebar.text_input("MySQL username", "root")
    password = st.sidebar.text_input("MySQL password", type="password")
    mysql_settings = (host, username, password)

def get_connection():
    if database == "SQLite":
        return sqlite3.connect(db_file)
    if mysql is None:
        raise Exception("Install mysql-connector-python first.")
    host, username, password = mysql_settings
    return mysql.connector.connect(host=host, user=username, password=password,
                                   database="weather_climate_db")

def create_table():
    con = get_connection()
    cur = con.cursor()
    if database == "SQLite":
        query = """CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT, city TEXT, date TEXT,
            temperature REAL, humidity REAL, rainfall REAL, condition TEXT)"""
    else:
        query = """CREATE TABLE IF NOT EXISTS weather (
            id INT AUTO_INCREMENT PRIMARY KEY, city VARCHAR(100), date DATE,
            temperature FLOAT, humidity FLOAT, rainfall FLOAT,
            condition_text VARCHAR(50))"""
    try:
        cur.execute(query)
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        cur.close()
        con.close()

def get_records(city=""):
    con = get_connection()
    cur = con.cursor()
    try:
        if city:
            mark = "?" if database == "SQLite" else "%s"
            cur.execute("SELECT * FROM weather WHERE city LIKE " + mark, ("%" + city + "%",))
        else:
            cur.execute("SELECT * FROM weather")
        return cur.fetchall()
    finally:
        cur.close()
        con.close()

def insert_record(city, date, temperature, humidity, rainfall, condition):
    con = get_connection()
    cur = con.cursor()
    if database == "SQLite":
        query = """INSERT INTO weather
        (city, date, temperature, humidity, rainfall, condition)
        VALUES (?, ?, ?, ?, ?, ?)"""
    else:
        query = """INSERT INTO weather
        (city, date, temperature, humidity, rainfall, condition_text)
        VALUES (%s, %s, %s, %s, %s, %s)"""
    try:
        cur.execute(query, (city, date, temperature, humidity, rainfall, condition))
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        cur.close()
        con.close()

def update_record(record_id, temperature, humidity, rainfall):
    con = get_connection()
    cur = con.cursor()
    mark = "?" if database == "SQLite" else "%s"
    query = ("UPDATE weather SET temperature = " + mark +
             ", humidity = " + mark + ", rainfall = " + mark + " WHERE id = " + mark)
    try:
        cur.execute(query, (temperature, humidity, rainfall, record_id))
        con.commit()
        return cur.rowcount
    except Exception:
        con.rollback()
        raise
    finally:
        cur.close()
        con.close()

def delete_record(record_id):
    con = get_connection()
    cur = con.cursor()
    mark = "?" if database == "SQLite" else "%s"
    try:
        cur.execute("DELETE FROM weather WHERE id = " + mark, (record_id,))
        con.commit()
        return cur.rowcount
    except Exception:
        con.rollback()
        raise
    finally:
        cur.close()
        con.close()

try:
    create_table()
    st.sidebar.success("Database connected")
except Exception as error:
    st.sidebar.error("Database connection failed")
    st.error(str(error))
    st.info("For MySQL, check that the server is running and credentials are correct.")
    st.stop()

st.subheader("Database: " + database)
create_tab, read_tab, update_tab, delete_tab = st.tabs(["Create", "Read", "Update", "Delete"])

with create_tab:
    st.subheader("Add Weather Record")
    with st.form("insert_form"):
        city = st.text_input("City")
        record_date = st.date_input("Date")
        temperature = st.number_input("Temperature (°C)", value=25.0)
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=50.0)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=0.0)
        condition = st.selectbox("Weather condition", ["Sunny", "Cloudy", "Rainy", "Windy", "Stormy", "Other"])
        submitted = st.form_submit_button("Insert Record")
        if submitted:
            if not city.strip():
                st.error("Please enter a city name.")
            else:
                try:
                    insert_record(city.strip(), record_date.isoformat(), temperature, humidity, rainfall, condition)
                    st.success("Record inserted successfully.")
                except Exception as error:
                    st.error("Insert failed: " + str(error))

with read_tab:
    st.subheader("View and Search Records")
    search_city = st.text_input("Search by city")
    try:
        records = get_records(search_city.strip())
        if records:
            st.dataframe(records, use_container_width=True)
            st.caption(str(len(records)) + " record(s) found.")
        else:
            st.info("No records found.")
    except Exception as error:
        st.error("Read failed: " + str(error))

with update_tab:
    st.subheader("Update Weather Record")
    try:
        records = get_records()
        if records:
            ids = [record[0] for record in records]
            selected_id = st.selectbox("Select record ID", ids, key="update_id")
            selected = next(record for record in records if record[0] == selected_id)
            st.write("Selected record:", selected)
            with st.form("update_form"):
                temp = st.number_input("New temperature (°C)", value=float(selected[3]))
                humidity = st.number_input("New humidity (%)", min_value=0.0, max_value=100.0, value=float(selected[4]))
                rainfall = st.number_input("New rainfall (mm)", min_value=0.0, value=float(selected[5]))
                submitted = st.form_submit_button("Update Record")
                if submitted:
                    if update_record(selected_id, temp, humidity, rainfall):
                        st.success("Record updated successfully.")
                    else:
                        st.warning("Record not found or no changes made.")
        else:
            st.info("No records available to update.")
    except Exception as error:
        st.error("Update failed: " + str(error))

with delete_tab:
    st.subheader("Delete Weather Record")
    try:
        records = get_records()
        if records:
            ids = [record[0] for record in records]
            selected_id = st.selectbox("Select record ID to delete", ids, key="delete_id")
            st.write("Selected record:", next(record for record in records if record[0] == selected_id))
            confirmed = st.checkbox("I confirm that I want to delete this record.")
            if st.button("Delete Record"):
                if confirmed:
                    if delete_record(selected_id):
                        st.success("Record deleted successfully.")
                        st.rerun()
                    else:
                        st.warning("Record not found.")
                else:
                    st.warning("Please confirm before deleting.")
        else:
            st.info("No records available to delete.")
    except Exception as error:
        st.error("Delete failed: " + str(error))

st.divider()
st.caption("Lab Exercise 10 | Python Streamlit and DB-API")
