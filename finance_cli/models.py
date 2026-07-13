"""
业务层：账目增删查统计
"""
from contextlib import closing
from db import get_connection


def add_record(amount: float, category: str, date: str, note: str = ""):
    """添加一条记账记录"""
    with closing(get_connection()) as conn:
        conn.execute(
            "INSERT INTO records (amount, category, date, note) VALUES (?, ?, ?, ?)",
            (amount, category, date, note),
        )
        conn.commit()


def get_records(month: str = None, category: str = None):
    """
    查询记录，支持按月份和分类筛选。
    month 格式: "YYYY-MM"
    """
    sql = "SELECT * FROM records WHERE 1=1"
    params = []

    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    if category and category != "全部":
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY date DESC, id DESC"

    with closing(get_connection()) as conn:
        rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]


def get_record_by_id(record_id: int):
    """按 ID 查询单条记录，不存在则返回 None"""
    with closing(get_connection()) as conn:
        row = conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()
        return dict(row) if row else None


def delete_record(record_id: int):
    """按 ID 删除记录，返回受影响行数"""
    with closing(get_connection()) as conn:
        cursor = conn.execute("DELETE FROM records WHERE id = ?", (record_id,))
        conn.commit()
        return cursor.rowcount


def get_category_stats(month: str = None):
    """
    按分类汇总统计（金额合计、笔数）。
    month 格式: "YYYY-MM"
    返回列表，每项包含 category, total_amount, count
    """
    sql = """
        SELECT category, SUM(amount) AS total_amount, COUNT(*) AS count
        FROM records
        WHERE 1=1
    """
    params = []

    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    sql += " GROUP BY category ORDER BY total_amount DESC"

    with closing(get_connection()) as conn:
        rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]
