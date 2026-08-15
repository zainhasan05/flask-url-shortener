import os
import sqlite3

# Define absolute path to database file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database.db')

def get_db_connection():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    # Allows accessing columns by name like a dictionary (e.g., row['original_url'])
    conn.row_factory = sqlite3.Row
    return conn

def insert_url(original_url, short_code):
    """Inserts a new long URL and its unique short code into the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO urls (original_url, short_code) VALUES (?, ?)',
        (original_url, short_code)
    )
    
    conn.commit()
    conn.close()

def get_url_by_code(short_code):
    """Fetches a URL record from the database using its short code."""
    conn = get_db_connection()
    
    url_data = conn.execute(
        'SELECT * FROM urls WHERE short_code = ?',
        (short_code,)
    ).fetchone()
    
    conn.close()
    return url_data

# Testing the functions
if __name__ == '__main__':
    # 1. Insert a sample URL
    test_url = "https://www.python.org"
    test_code = "py123"
    
    insert_url(test_url, test_code)
    print("Sample URL inserted successfully!")

    # 2. Query the inserted URL using its short code
    result = get_url_by_code(test_code)
    
    if result:
        print("--- Record Found ---")
        print(f"ID: {result['id']}")
        print(f"Original URL: {result['original_url']}")
        print(f"Short Code: {result['short_code']}")
        print(f"Created At: {result['created_at']}")