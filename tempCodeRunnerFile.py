import cv2
import requests
from vision.face_detector import detect
from intelligence.heuristics import HeuristicEngine
from network.ids_reader import read_suricata_alerts

API_URL = "http://127.0.0.1:8000/log"

engine = HeuristicEngine()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    faces, boxes = detect(frame)
    score = engine.update(faces)
    status = engine.risk_level()
    
    network_alerts = read_suricata_alerts()
total_risk = score + (network_alerts * 3)

if total_risk >= 8:
    final_status = "CHEATING RISK"
elif total_risk >= 4:
    final_status = "SUSPICIOUS"
else:
    final_status = "SAFE"

    # Send to backend every 2 seconds (simple throttle)
    try:
        requests.post(API_URL, json={
            "faces": faces,
            "risk_score": score,
            "status": status
        })
    except:
        pass

    for (x,y,w,h) in boxes:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    cv2.putText(frame, f"Risk: {score} ({status})",
                (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

    cv2.imshow("CheatShield Phase 3", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
