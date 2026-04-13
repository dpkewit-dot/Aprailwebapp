from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return "Two Tier App Running Successfully!"

@app.route('/db')
def db():
    conn = mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="testdb"
    )
    return "Connected to MySQL DB!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)