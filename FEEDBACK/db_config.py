import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sivaji@771",
        database="feedback_db",
        auth_plugin="mysql_native_password"
    )