"""
数据库层：连接管理、建表
"""
import sqlite3
from contextlib import closing
from config import DB_PATH


def get_connection():
    """返回一个新的 sqlite3 数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """初始化数据库，建表（如不存在则创建）"""
    with closing(get_connection()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS records (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                amount     REAL    NOT NULL,
                category   TEXT    NOT NULL,
                date       TEXT    NOT NULL,
                note       TEXT    DEFAULT '',
                created_at TEXT    DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
