"""SQLite storage layer for users, services and orders."""

import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Optional

from .config import DB_PATH, logger


@contextmanager
def _conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    with _conn() as c:
        c.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id    INTEGER PRIMARY KEY,
                username   TEXT,
                full_name  TEXT,
                language   TEXT DEFAULT 'uz',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS services (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                description TEXT NOT NULL,
                price       TEXT NOT NULL,
                created_at  TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS orders (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL,
                service_id  INTEGER,
                name        TEXT NOT NULL,
                contact     TEXT NOT NULL,
                details     TEXT,
                status      TEXT NOT NULL DEFAULT 'new',
                created_at  TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS ai_usage (
                user_id INTEGER NOT NULL,
                date    TEXT NOT NULL,
                count   INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (user_id, date)
            );

            CREATE TABLE IF NOT EXISTS client_requests (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL,
                type        TEXT NOT NULL,
                summary     TEXT,
                order_id    INTEGER,
                status      TEXT NOT NULL DEFAULT 'open',
                created_at  TEXT NOT NULL,
                resolved_at TEXT
            );
            """
        )
        # Seed default services if none exist
        cur = c.execute("SELECT COUNT(*) AS n FROM services")
        if cur.fetchone()["n"] == 0:
            now = datetime.utcnow().isoformat()
            seed = [
                (
                    "AI Chat-bot ishlab chiqish / Разработка AI чат-бота",
                    "Telegram, Instagram va veb-sayt uchun aqlli chat-bot. "
                    "Умный чат-бот для Telegram, Instagram и сайта.",
                    "$300+",
                    now,
                ),
                (
                    "AI Sotuv assistenti / AI Ассистент продаж",
                    "Mijozlar bilan avtomatik muloqot va sotuv. "
                    "Автоматическая коммуникация с клиентами и продажи.",
                    "$500+",
                    now,
                ),
                (
                    "AI Kontent generatori / AI Генератор контента",
                    "Maqolalar, postlar, reklama matnlari. "
                    "Статьи, посты, рекламные тексты.",
                    "$150+",
                    now,
                ),
                (
                    "AI Biznes avtomatlashtirish / AI Автоматизация бизнеса",
                    "CRM integratsiyasi, hisobotlar, biznes jarayonlar. "
                    "Интеграция CRM, отчёты, бизнес-процессы.",
                    "$800+",
                    now,
                ),
            ]
            c.executemany(
                "INSERT INTO services (name, description, price, created_at) VALUES (?,?,?,?)",
                seed,
            )
        logger.info("Database initialized at %s", DB_PATH)


# ---------- Users ----------

def upsert_user(user_id: int, username: Optional[str], full_name: str) -> None:
    with _conn() as c:
        c.execute(
            """
            INSERT INTO users (user_id, username, full_name, created_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                username = excluded.username,
                full_name = excluded.full_name
            """,
            (user_id, username, full_name, datetime.utcnow().isoformat()),
        )


def set_language(user_id: int, lang: str) -> None:
    with _conn() as c:
        c.execute("UPDATE users SET language = ? WHERE user_id = ?", (lang, user_id))


def get_language(user_id: int) -> str:
    with _conn() as c:
        row = c.execute("SELECT language FROM users WHERE user_id = ?", (user_id,)).fetchone()
        return row["language"] if row and row["language"] else "uz"


def all_user_ids() -> list[int]:
    with _conn() as c:
        return [row["user_id"] for row in c.execute("SELECT user_id FROM users")]


# ---------- Services ----------

def list_services() -> list[sqlite3.Row]:
    with _conn() as c:
        return c.execute("SELECT * FROM services ORDER BY id").fetchall()


def get_service(service_id: int) -> Optional[sqlite3.Row]:
    with _conn() as c:
        return c.execute("SELECT * FROM services WHERE id = ?", (service_id,)).fetchone()


def add_service(name: str, description: str, price: str) -> int:
    with _conn() as c:
        cur = c.execute(
            "INSERT INTO services (name, description, price, created_at) VALUES (?,?,?,?)",
            (name, description, price, datetime.utcnow().isoformat()),
        )
        return cur.lastrowid


def delete_service(service_id: int) -> bool:
    with _conn() as c:
        cur = c.execute("DELETE FROM services WHERE id = ?", (service_id,))
        return cur.rowcount > 0


# ---------- Orders ----------

def create_order(
    user_id: int, service_id: Optional[int], name: str, contact: str, details: str
) -> int:
    with _conn() as c:
        cur = c.execute(
            """
            INSERT INTO orders (user_id, service_id, name, contact, details, status, created_at)
            VALUES (?, ?, ?, ?, ?, 'new', ?)
            """,
            (user_id, service_id, name, contact, details, datetime.utcnow().isoformat()),
        )
        return cur.lastrowid


def update_order_status(order_id: int, status: str) -> Optional[int]:
    """Update order status and return user_id of the order owner."""
    with _conn() as c:
        c.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
        row = c.execute("SELECT user_id FROM orders WHERE id = ?", (order_id,)).fetchone()
        return row["user_id"] if row else None


def list_orders(limit: int = 20) -> list[sqlite3.Row]:
    with _conn() as c:
        return c.execute(
            "SELECT * FROM orders ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()


# ---------- Client requests ----------

def add_request(
    user_id: int, type_: str, summary: str = "", order_id: Optional[int] = None
) -> int:
    with _conn() as c:
        cur = c.execute(
            """
            INSERT INTO client_requests (user_id, type, summary, order_id, status, created_at)
            VALUES (?, ?, ?, ?, 'open', ?)
            """,
            (user_id, type_, summary, order_id, datetime.utcnow().isoformat()),
        )
        return cur.lastrowid


def get_request(req_id: int) -> Optional[sqlite3.Row]:
    with _conn() as c:
        return c.execute(
            "SELECT * FROM client_requests WHERE id = ?", (req_id,)
        ).fetchone()


def set_request_status(req_id: int, status: str) -> Optional[int]:
    with _conn() as c:
        resolved = datetime.utcnow().isoformat() if status == "resolved" else None
        c.execute(
            "UPDATE client_requests SET status = ?, resolved_at = ? WHERE id = ?",
            (status, resolved, req_id),
        )
        row = c.execute(
            "SELECT user_id FROM client_requests WHERE id = ?", (req_id,)
        ).fetchone()
        return row["user_id"] if row else None


def resolve_user_open_requests(user_id: int) -> int:
    with _conn() as c:
        cur = c.execute(
            "UPDATE client_requests SET status='resolved', resolved_at=? "
            "WHERE user_id = ? AND status='open'",
            (datetime.utcnow().isoformat(), user_id),
        )
        return cur.rowcount


def get_user(user_id: int) -> Optional[sqlite3.Row]:
    with _conn() as c:
        return c.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()


def list_clients() -> list[sqlite3.Row]:
    """All users who have any orders or requests, with open-counts."""
    with _conn() as c:
        return c.execute(
            """
            SELECT u.user_id, u.username, u.full_name,
                   COALESCE((SELECT COUNT(*) FROM orders o WHERE o.user_id = u.user_id), 0) AS orders_count,
                   COALESCE((SELECT COUNT(*) FROM client_requests r
                             WHERE r.user_id = u.user_id AND r.status='open'), 0) AS open_count
            FROM users u
            WHERE EXISTS (SELECT 1 FROM orders o WHERE o.user_id = u.user_id)
               OR EXISTS (SELECT 1 FROM client_requests r WHERE r.user_id = u.user_id)
            ORDER BY open_count DESC, u.user_id DESC
            """
        ).fetchall()


def get_user_orders(user_id: int) -> list[sqlite3.Row]:
    with _conn() as c:
        return c.execute(
            "SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC", (user_id,)
        ).fetchall()


def get_user_requests(user_id: int) -> list[sqlite3.Row]:
    with _conn() as c:
        return c.execute(
            "SELECT * FROM client_requests WHERE user_id = ? ORDER BY id DESC",
            (user_id,),
        ).fetchall()


# ---------- Stats ----------

def stats() -> dict:
    with _conn() as c:
        users = c.execute("SELECT COUNT(*) AS n FROM users").fetchone()["n"]
        orders = c.execute("SELECT COUNT(*) AS n FROM orders").fetchone()["n"]
        services = c.execute("SELECT COUNT(*) AS n FROM services").fetchone()["n"]
    return {"users": users, "orders": orders, "services": services}


# ---------- AI usage limit ----------

def incr_ai_usage(user_id: int) -> int:
    today = datetime.utcnow().date().isoformat()
    with _conn() as c:
        c.execute(
            """
            INSERT INTO ai_usage (user_id, date, count) VALUES (?, ?, 1)
            ON CONFLICT(user_id, date) DO UPDATE SET count = count + 1
            """,
            (user_id, today),
        )
        row = c.execute(
            "SELECT count FROM ai_usage WHERE user_id = ? AND date = ?",
            (user_id, today),
        ).fetchone()
        return row["count"] if row else 0


def get_ai_usage(user_id: int) -> int:
    today = datetime.utcnow().date().isoformat()
    with _conn() as c:
        row = c.execute(
            "SELECT count FROM ai_usage WHERE user_id = ? AND date = ?",
            (user_id, today),
        ).fetchone()
        return row["count"] if row else 0
