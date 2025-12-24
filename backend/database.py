import sqlite3
import json
from .security import SecurityManager

class DatabaseManager:
    def __init__(self, db_path="secure_wallet.db", security_manager: SecurityManager = None):
        self.db_path = db_path
        self.sec = security_manager
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        # We store everything as encrypted blobs or text strings
        c.execute('''CREATE TABLE IF NOT EXISTS transactions
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      encrypted_data TEXT,
                      timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
        conn.commit()
        conn.close()

    def add_transaction(self, data: dict):
        """Encrypts and saves a transaction dictionary."""
        if not self.sec:
            raise ValueError("Security Manager not initialized")
            
        json_str = json.dumps(data)
        encrypted_str = self.sec.encrypt_data(json_str)
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("INSERT INTO transactions (encrypted_data) VALUES (?)", (encrypted_str,))
        conn.commit()
        conn.close()

    def get_all_transactions(self):
        """Retrieves and decrypts all transactions."""
        if not self.sec:
            raise ValueError("Security Manager not initialized")

        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT id, encrypted_data, timestamp FROM transactions ORDER BY id DESC")
        rows = c.fetchall()
        conn.close()

        results = []
        for row in rows:
            try:
                decrypted_json = self.sec.decrypt_data(row[1])
                data = json.loads(decrypted_json)
                data['id'] = row[0]
                data['created_at'] = row[2]
                results.append(data)
            except Exception as e:
                print(f"Error decrypting row {row[0]}: {e}")
        
        return results
