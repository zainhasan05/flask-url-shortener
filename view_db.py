from db import get_db_connection

# Open connection and query all records
conn = get_db_connection()
rows = conn.execute('SELECT * FROM urls').fetchall()
conn.close()

# Print formatted table
if not rows:
    print("Database table 'urls' is currently empty.")
else:
    print(f"\n{'ID':<5} | {'Short Code':<12} | {'Created At':<22} | {'Original URL'}")
    print("-" * 80)
    for row in rows:
        print(f"{row['id']:<5} | {row['short_code']:<12} | {str(row['created_at']):<22} | {row['original_url']}")
    print(f"\nTotal links stored: {len(rows)}\n")