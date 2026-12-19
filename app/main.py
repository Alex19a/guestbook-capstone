from contextlib import asynccontextmanager
import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.config import settings


def init_db():
    with psycopg.connect(settings.database_url) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id SERIAL PRIMARY KEY,
                    author VARCHAR(100) NOT NULL,
                    text TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
        conn.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        init_db()
    except Exception as e:
        print(f"DB init skipped or failed: {e}")
    yield


app = FastAPI(title="Guestbook Capstone", version=settings.app_version, lifespan=lifespan)


class MessageIn(BaseModel):
    author: str
    text: str


@app.get("/health")
def health():
    return {"status": "ok", "version": settings.app_version}


@app.get("/messages")
def get_messages():
    try:
        with psycopg.connect(settings.database_url) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, author, text FROM messages ORDER BY id DESC;")
                rows = cur.fetchall()
        return [{"id": r[0], "author": r[1], "text": r[2]} for r in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/messages", status_code=201)
def create_message(msg: MessageIn):
    try:
        with psycopg.connect(settings.database_url) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO messages (author, text) VALUES (%s, %s) RETURNING id;",
                    (msg.author, msg.text),
                )
                new_id = cur.fetchone()[0]
            conn.commit()
        return {"id": new_id, "author": msg.author, "text": msg.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
