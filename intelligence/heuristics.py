import time

class HeuristicEngine:
    def __init__(self):
        self.last_face_time = time.time()
        self.risk_score = 0

    def update(self, face_count):
        current_time = time.time()

        # No face detected
        if face_count == 0:
            if current_time - self.last_face_time > 3:
                self.risk_score += 3
                self.last_face_time = current_time

        # Multiple faces
        elif face_count > 1:
            self.risk_score += 5
            self.last_face_time = current_time

        # Single face (normal)
        else:
            self.last_face_time = current_time

        return self.risk_score

    def risk_level(self):
        if self.risk_score >= 6:
            return "CHEATING RISK"
        elif self.risk_score >= 3:
            return "SUSPICIOUS"
        else:
            return "SAFE"
