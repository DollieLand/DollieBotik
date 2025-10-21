import sqlite3
Set-Content -Path db_init.py -Value @"
import sqlite3

conn = sqlite3.connect('dollie.db')
c = conn.cursor()

c.execute(\"\"\"\nCREATE TABLE IF NOT EXISTS parcels (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    tracking_number TEXT UNIQUE NOT NULL,\n    status TEXT NOT NULL,\n    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n)\n\"\"\")

c.execute(\"\"\"\nCREATE TABLE IF NOT EXISTS history (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    tracking_number TEXT NOT NULL,\n    status TEXT NOT NULL,\n    note TEXT,\n    admin_id INTEGER,\n    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n    FOREIGN KEY(tracking_number) REFERENCES parcels(tracking_number)\n)\n\"\"\")

conn.commit()
conn.close()
print('DB initialized (dollie.db)')
