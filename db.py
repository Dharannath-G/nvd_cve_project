import sqlite3

def create_database():
    connection = sqlite3.connect("cves.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cves (
            cve_id TEXT PRIMARY KEY,
            description TEXT,
            published_date TEXT,
            last_modified TEXT,
            cvss_v2 REAL,
            cvss_v3 REAL
        )
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_database()
    print("CVE database setup completed")