@echo off
echo Starting CheatShield AI...

start cmd /k uvicorn backend.api:app --host 0.0.0.0 --port 8000
timeout /t 3 >nul
start cmd /k python main.py

echo CheatShield is running.
echo Open browser at http://localhost:8000
pause
