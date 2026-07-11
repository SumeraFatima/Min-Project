import sqlite3
import os

DATABASE_PATH = 'history.db'

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database schema if it doesn't exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            news_text TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    print("[INFO] SQLite Database initialized successfully.")

def add_history(news_text, prediction, confidence):
    """Adds a new record to the prediction history."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO history (news_text, prediction, confidence)
            VALUES (?, ?, ?)
        ''', (news_text, prediction, confidence))
        conn.commit()
        # Get the ID of the newly inserted row
        inserted_id = cursor.lastrowid
        conn.close()
        return inserted_id
    except Exception as e:
        print(f"[ERROR] Failed to add history: {e}")
        return None

def get_history():
    """Fetches all history records from the database, newest first."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, news_text, prediction, confidence, timestamp 
            FROM history 
            ORDER BY timestamp DESC
        ''')
        rows = cursor.fetchall()
        
        # Convert sqlite3.Row objects to dictionaries
        history_list = []
        for row in rows:
            history_list.append({
                'id': row['id'],
                'news_text': row['news_text'],
                'prediction': row['prediction'],
                'confidence': row['confidence'],
                'timestamp': row['timestamp']
            })
        conn.close()
        return history_list
    except Exception as e:
        print(f"[ERROR] Failed to fetch history: {e}")
        return []

def delete_history(record_id):
    """Deletes a specific history record by ID."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM history WHERE id = ?', (record_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"[ERROR] Failed to delete history record {record_id}: {e}")
        return False

def clear_all_history():
    """Deletes all history records from the database."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM history')
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"[ERROR] Failed to clear history: {e}")
        return False
