"""SQLite connections and explicit selection of sample or imported data."""
import os
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent
DB_PATH = Path(os.environ.get("FOODMAP_DB", BASE / "foodmap.db"))

def get_conn(path=None):
    """Open a connection with row names and foreign-key enforcement enabled."""
    conn = sqlite3.connect(path or DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def ensure_db(path=None):
    """Generate only the default sample database; never substitute it for real data."""
    path = Path(path or DB_PATH)
    if not path.exists():
        if path.resolve() != (BASE / "foodmap.db").resolve():
            raise FileNotFoundError(f"Database {path} does not exist; run the real-data import first.")
        from generate_sample_data import generate
        from load_data import build_database
        data_dir = BASE / "data"
        if not (data_dir / "areas.csv").exists():
            generate(data_dir)
        build_database(path, data_dir)
    return path
