import os
import psycopg2
from fastapi import FastAPI

app = FastAPI()
PORT = int(os.getenv("PORT", "4002"))
DATABASE_URL = os.getenv("DATABASE_URL")

def get_conn():
    return psycopg2.connect(DATABASE_URL)

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/api/orders")
def list_orders():
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, user_id, item, amount FROM orders ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [{"id": r[0], "user_id": r[1], "item": r[2], "amount": float(r[3])} for r in rows]
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=PORT)
