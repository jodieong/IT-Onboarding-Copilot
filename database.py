
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "onboarding.db"

def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)

def initialize_database():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                contact TEXT NOT NULL,
                email TEXT,
                devices INTEGER DEFAULT 0,
                status TEXT DEFAULT 'Not Started',
                start_date TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS device_inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                device_name TEXT NOT NULL,
                serial_number TEXT,
                operating_system TEXT,
                enrollment_status TEXT DEFAULT 'Pending',
                agent_status TEXT DEFAULT 'Not Installed',
                FOREIGN KEY (customer_id) REFERENCES customers(id)
            )
        """)

def get_customers():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM customers ORDER BY id DESC"
        ).fetchall()

def add_customer(company, contact, email, devices, start_date):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO customers
            (company, contact, email, devices, start_date)
            VALUES (?, ?, ?, ?, ?)
        """, (company, contact, email, devices, start_date))

def update_customer_status(customer_id, status):
    with get_connection() as conn:
        conn.execute(
            "UPDATE customers SET status = ? WHERE id = ?",
            (status, customer_id)
        )

def add_device(customer_id, device_name, serial_number, operating_system):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO device_inventory
            (customer_id, device_name, serial_number, operating_system)
            VALUES (?, ?, ?, ?)
        """, (customer_id, device_name, serial_number, operating_system))

def get_devices():
    with get_connection() as conn:
        return conn.execute("""
            SELECT
                device_inventory.id,
                customers.company,
                device_inventory.device_name,
                device_inventory.serial_number,
                device_inventory.operating_system,
                device_inventory.enrollment_status,
                device_inventory.agent_status
            FROM device_inventory
            JOIN customers
            ON device_inventory.customer_id = customers.id
            ORDER BY device_inventory.id DESC
                """).fetchall()
def update_device_status(device_id, enrollment_status, agent_status):
    with get_connection() as conn:
        conn.execute("""
            UPDATE device_inventory
            SET enrollment_status = ?,
                agent_status = ?
            WHERE id = ?
        """, (enrollment_status, agent_status, device_id))