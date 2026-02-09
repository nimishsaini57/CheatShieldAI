import cv2
import requests

from vision.face_detector import detect
from intelligence.heuristics import HeuristicEngine
from network.ids_reader import read_suricata_alerts
from security.clamav_scanner import clamav_scan
from security.yara_scanner import yara_scan_file

# ------------------- API ENDPOINTS -------------------
LOG_API_URL = "http://127.0.0.1:8000/log"
EXAM_STATUS_URL = "http://127.0.0.1:8000/exam_status"

# ------------------- INITIALIZATION -------------------
engine = HeuristicEngine()
cap = cv2.VideoCapture(0)

print("[INFO] CheatShield AI Engine started")

# =================== MAIN LOOP ===================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ---------- WEB CONTROL: START / STOP EXAM ----------
    try:
        response = requests.get(EXAM_STATUS_URL, timeout=0.3)
        status = response.json()

        if not status.get("running", False):
            cv2.putText(
                frame,
                "EXAM NOT STARTED",
                (40, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )
            cv2.imshow("CheatShield", frame)

            if cv2.waitKey(1) & 0xFF == 27:
                break

            continue

    except Exception as e:
        print("[WARN] Backend not reachable:", e)
        # continue execution even if backend is down

    # ---------- PHASE 1: FACE DETECTION ----------
    faces, boxes = detect(frame)

    # ---------- PHASE 2: HEURISTIC ANALYSIS ----------
    heuristic_score = engine.update(faces)

    # ---------- PHASE 4.2: NETWORK IDS ----------
    network_alerts = read_suricata_alerts()

    # ---------- RISK FUSION ----------
    total_risk = heuristic_score + (network_alerts * 3)

    if total_risk >= 8:
        final_status = "CHEATING RISK"
    elif total_risk >= 4:
        final_status = "SUSPICIOUS"
    else:
        final_status = "SAFE"

    # ---------- PHASE 4.4: MALWARE & TOOL DETECTION ----------
    malware_detected = clamav_scan(".")
    yara_hits = yara_scan_file(".")

    if malware_detected:
        total_risk += 5

    if yara_hits > 0:
        total_risk += (yara_hits * 2)

    # ---------- BACKEND LOGGING ----------
    try:
        requests.post(
            LOG_API_URL,
            json={
                "faces": faces,
                "risk_score": total_risk,
                "status": final_status
            },
            timeout=0.3
        )
    except Exception as e:
        print("[WARN] Logging failed:", e)

    # ---------- VISUALIZATION ----------
    for (x, y, w, h) in boxes:
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    cv2.putText(
        frame,
        f"Faces: {faces}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Risk Score: {total_risk}",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )

    cv2.putText(
        frame,
        f"Status: {final_status}",
        (10, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.imshow("CheatShield Phase 5", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ------------------- CLEANUP -------------------
cap.release()
cv2.destroyAllWindows()
print("[INFO] CheatShield stopped safely")
