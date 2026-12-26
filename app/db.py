from pathlib import Path
import aiosqlite
from app.config import settings

async def init_db():
    Path(settings.database_path).parent.mkdir(parents=True, exist_ok=True)
    async with aiosqlite.connect(settings.database_path) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_user_id INTEGER NOT NULL,
                action TEXT NOT NULL,
                details TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        await db.commit()

async def audit(user_id: int, action: str, details: str = ""):
    async with aiosqlite.connect(settings.database_path) as db:
        await db.execute(
            "INSERT INTO audit_log (telegram_user_id, action, details) VALUES (?, ?, ?)",
            (user_id, action, details[:1000])
        )
        await db.commit()

async def recent_audit(limit: int = 8):
    async with aiosqlite.connect(settings.database_path) as db:
        cursor = await db.execute(
            "SELECT telegram_user_id, action, details, created_at FROM audit_log ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        return await cursor.fetchall()
