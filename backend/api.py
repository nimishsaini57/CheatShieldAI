from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # hackathon safe
    allow_methods=["*"],
    allow_headers=["*"],
)


import sqlite3
import os

from backend.database import init_db, insert_event
from analytics.benford import benford_score

# ------------------- APP INIT -------------------
app = FastAPI(title="CheatShield API")

# ------------------- PATH SETUP -------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(BASE_DIR, "web")
DB_PATH = os.path.join(BASE_DIR, "exam.db")

# ------------------- DATABASE INIT -------------------
init_db()

# ------------------- GLOBAL STATE -------------------
exam_running = False

# ------------------- STATIC FILES -------------------
app.mount("/web", StaticFiles(directory=WEB_DIR), name="web")

# ------------------- CORE APIs -------------------

@app.post("/log")
def log_event(data: dict):
    faces = int(data.get("faces", 0))
    risk_score = int(data.get("risk_score", 0))
    status = data.get("status", "UNKNOWN")

    insert_event(
        faces=faces,
        risk_score=risk_score,
        status=status
    )

    return {"message": "Event logged successfully"}

# ------------------- BENFORD ANALYSIS -------------------

@app.post("/benford")
def benford_analysis(data: dict):
    """
    Benford's Law analysis for numeric answers
    """
    numbers = data.get("answers", [])
    score = benford_score(numbers)
    return {"benford_score": score}

# ------------------- SESSION DATA (ADMIN) -------------------

@app.get("/sessions")
def get_sessions():
    """
    Fetch recent exam sessions for admin dashboard
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    rows = cur.execute("""
        SELECT id, faces, risk_score, status, timestamp
        FROM sessions
        ORDER BY id DESC
        LIMIT 50
    """).fetchall()

    conn.close()

    return [
        {
            "id": r[0],
            "faces": r[1],
            "risk_score": r[2],
            "status": r[3],
            "timestamp": r[4]
        }
        for r in rows
    ]

# ------------------- EXAM CONTROL -------------------

@app.post("/start_exam")
def start_exam():
    """
    Start the exam (web-controlled)
    """
    global exam_running
    exam_running = True
    return {"status": "exam started"}

@app.post("/stop_exam")
def stop_exam():
    """
    Stop the exam (web-controlled)
    """
    global exam_running
    exam_running = False
    return {"status": "exam stopped"}

@app.get("/exam_status")
def exam_status():
    """
    Check if exam is running
    """
    return {"running": exam_running}

# ------------------- WEB PAGES -------------------

@app.get("/")
def home():
    """
    Candidate page
    """
    return FileResponse(os.path.join(WEB_DIR, "candidate.html"))

@app.get("/admin")
def admin():
    """
    Admin dashboard page
    """
    return FileResponse(os.path.join(WEB_DIR, "admin.html"))
