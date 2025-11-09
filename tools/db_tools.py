import os
import tempfile
import mysql.connector
import subprocess
import re
from dotenv import load_dotenv

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")
MYSQL_PORT = os.getenv("MYSQL_PORT", 3306)


def create_temp_mysql_db_from_dump(dump_file_path: str) -> dict:
    """
    Creates or reuses a MySQL database named after the uploaded .sql file.
    Loads the dump into it safely (disables foreign key checks).
    Returns connection info.
    """
    base_name = os.path.basename(dump_file_path)
    db_name = os.path.splitext(base_name)[0]
    db_name = re.sub(r"[^0-9a-zA-Z_]", "_", db_name)

    # Connect to MySQL
    conn = mysql.connector.connect(
        host=MYSQL_HOST, user=MYSQL_USER, password=MYSQL_PASSWORD, port=MYSQL_PORT
    )
    cursor = conn.cursor()

    # Recreate DB safely
    cursor.execute(f"DROP DATABASE IF EXISTS `{db_name}`")
    cursor.execute(f"CREATE DATABASE `{db_name}`")
    conn.commit()
    cursor.close()
    conn.close()

    print(f"🆕 Database {db_name} created or reset successfully.")

    # Read and clean SQL dump
    with open(dump_file_path, "r", encoding="utf-8", errors="ignore") as f:
        dump_content = f.read()

    dump_content = re.sub(r"(?i)USE\s+`?\w+`?;", "", dump_content)
    dump_content = dump_content.encode("utf-8", "ignore").decode("utf-8")

    # Wrap dump with disable/enable FK checks
    dump_content = f"SET FOREIGN_KEY_CHECKS=0;\n{dump_content}\nSET FOREIGN_KEY_CHECKS=1;"

    # Write to temp file
    with tempfile.NamedTemporaryFile(mode="w", suffix=".sql", delete=False, encoding="utf-8") as temp_f:
        temp_f.write(dump_content)
        temp_path = temp_f.name

    # Import dump
    cmd = [
        "mysql",
        f"--host={MYSQL_HOST}",
        f"--user={MYSQL_USER}",
        f"--password={MYSQL_PASSWORD}",
        f"--port={MYSQL_PORT}",
        db_name,
    ]

    result = subprocess.run(
        cmd,
        stdin=open(temp_path, "r", encoding="utf-8", errors="ignore"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    # Remove temp file
    os.remove(temp_path)

    if result.returncode != 0:
        print("❌ Error loading SQL dump:")
        print(result.stderr)
    else:
        print(f"✅ Successfully loaded dump into database: {db_name}")

    return {
        "host": MYSQL_HOST,
        "user": MYSQL_USER,
        "password": MYSQL_PASSWORD,
        "port": MYSQL_PORT,
        "database": db_name,
    }


def drop_temp_mysql_db(mysql_config):
    """Drops the temporary MySQL database created from a dump."""
    try:
        if isinstance(mysql_config, dict):
            db_name = mysql_config.get("database")
        else:
            db_name = mysql_config

        if not db_name:
            print("⚠️ No database name provided — skipping drop.")
            return

        print(f"🗑️ Dropping database: {db_name}")

        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            port=MYSQL_PORT,
        )
        cursor = conn.cursor()
        cursor.execute(f"DROP DATABASE IF EXISTS `{db_name}`")
        conn.commit()
        cursor.close()
        conn.close()

        print(f"✅ Database {db_name} dropped successfully.")

    except Exception as e:
        print(f"⚠️ Warning: could not drop temp DB - {e}")
