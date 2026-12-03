Weather Pattern and Climate Analysis
A simple Streamlit web application for managing weather records using Python DB-API with SQLite and MySQL.
Features
- Select SQLite or MySQL from the sidebar
- Create weather records
- View all weather records in a table
- Search records by city
- Update temperature, humidity, and rainfall using the record ID
- Delete records after confirmation
- Parameterized SQL queries
- Commit and rollback transaction handling
- Database cursors and connections are closed after use
Weather record fields
- ID
- City
- Date
- Temperature
- Humidity
- Rainfall
- Weather condition
Project files
weather-climate-analysis/
├── app.py
├── requirements.txt
├── weather_climate.db
├── README.md
└── .gitignore
Requirements
- Python 3
- Streamlit
- SQLite (included with Python)
- MySQL Server (only if using MySQL)
- MySQL Connector/Python (only if using MySQL)
Setup
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
cd weather-climate-analysis
2. Create and activate a virtual environment (recommended)
macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate
3. Install packages
python3 -m pip install -r requirements.txt
4. Run the application
python3 -m streamlit run app.py
Streamlit will display a local URL in the terminal. Open that URL in your browser.
Using SQLite
1. Select SQLite in the sidebar.
2. Keep the database filename as weather_climate.db.
3. Use the Create, Read, Update, and Delete tabs.
The application creates the weather table if it does not already exist.
Using MySQL
1. Make sure the MySQL Server is installed and running.
2. Make sure the database weather_climate_db exists.
3. Install the dependencies using requirements.txt.
4. Select MySQL in the sidebar.
5. Enter your MySQL host, username, and password.
For a local MySQL server, the host is commonly localhost.

The application expects a database named weather_climate_db and creates the weather table if it does not already exist.

Security: Do not put your MySQL password in this repository, README, or source code. Enter it in the application's password field. Do not commit .env files or credentials.
Deployment note
The SQLite database file stored in a deployed app may not provide durable storage across redeployments or restarts on hosting platforms with temporary filesystems. For a deployed application that needs persistent shared data, use a hosted MySQL database and configure its connection details securely through the hosting platform's secrets/settings. Do not publish database passwords.
Author
TEJAS K
Register Number: 2647260
Class: 2 MCA-B
Lab
Lab Exercise 10 – Develop a web application using Streamlit and DB-API.