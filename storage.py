import sqlite3
import json

from pathlib import Path
from contextlib import closing


DATA_DIR = Path(__file__).resolve().parent / "data"
DB_PATH = DATA_DIR / "monitor.db"


def initialize_database(path=DB_PATH):

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(path)) as connection:

        with connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS samples (
                    id INTEGER PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    cpu REAL NOT NULL,
                    ram REAL NOT NULL,
                    disk REAL NOT NULL,
                    upload REAL NOT NULL,
                    download REAL NOT NULL,
                    alerts TEXT NOT NULL
                )
            """)


def save_sample(sample, path=DB_PATH):

    with closing(sqlite3.connect(path)) as connection:

        with connection:

            connection.execute("""
                INSERT INTO samples (
                    timestamp, cpu, ram, disk,
                    upload, download, alerts
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                sample["timestamp"],
                sample["cpu"],
                sample["ram"],
                sample["disk"],
                sample["upload"],
                sample["download"],
                json.dumps(sample["alerts"])
            ))
