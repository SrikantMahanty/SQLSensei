import mysql.connector
from mysql.connector import Error

def test_mysql_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",          # your MySQL host
            user="root",               # your MySQL username
            password="$k8XU9VDz",   # your MySQL password
            database="genai_db",       # database to test
            port=3306            # default MySQL port
        )

        if conn.is_connected():
            db_info = conn.get_server_info()
            print(f"✅ Connected to MySQL Server version {db_info}")
            cursor = conn.cursor()
            cursor.execute("SHOW DATABASES;")
            print("\n📚 Available databases:")
            for db in cursor.fetchall():
                print(" -", db[0])
            cursor.close()
            conn.close()
            print("\n✅ Connection closed successfully.")
        else:
            print("❌ Connection failed.")
    except Error as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_mysql_connection()
