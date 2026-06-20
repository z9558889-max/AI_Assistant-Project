import sqlite3
import uuid

DB_NAME = "chat.db"


# =========================
# 初始化数据库
# =========================
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 会话表
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sessions (
        id TEXT PRIMARY KEY,
        title TEXT
    )
    """)

    # 消息表
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        role TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()


# =========================
# 创建新会话（关键：修复你报错的函数）
# =========================
def create_session(title="新对话"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    session_id = str(uuid.uuid4())

    cursor.execute(
        "INSERT INTO sessions (id, title) VALUES (?, ?)",
        (session_id, title)
    )

    conn.commit()
    conn.close()

    return session_id


# =========================
# 获取所有会话
# =========================
def get_sessions():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, title FROM sessions ORDER BY rowid DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows


# =========================
# 保存消息
# =========================
def save_message(session_id, role, message):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO messages (session_id, role, message)
    VALUES (?, ?, ?)
    """, (session_id, role, message))

    conn.commit()
    conn.close()


# =========================
# 获取某个会话的消息
# =========================
def get_messages(session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT role, message FROM messages
    WHERE session_id=?
    ORDER BY id ASC
    """, (session_id,))

    rows = cursor.fetchall()

    conn.close()
    return rows


# =========================
# 删除会话（含消息一起删）
# =========================
def delete_session(session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM sessions WHERE id=?", (session_id,))
    cursor.execute("DELETE FROM messages WHERE session_id=?", (session_id,))

    conn.commit()
    conn.close()