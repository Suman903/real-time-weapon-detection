
from ultralytics import YOLO
import cv2
import time
import winsound

# Load trained weapon detection model
model = YOLO("runs/detect/runs/weapon_yolo11n-2/weights/best.pt")

# HP built-in webcam
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Could not open webcam")
    exit()

print("Real-time weapon detection started.")
print("Press Q to stop.")

last_alert = 0
alert_cooldown = 3

# Preliminary object-based risk categories
risk_levels = {
    "Handgun": "HIGH",
    "Rifle": "HIGH",
    "Shotgun": "HIGH",
    "Knife": "CONTEXT-DEPENDENT"
}

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera frame not received.")
        break

    results = model.predict(
        frame,
        imgsz=416,
        conf=0.45,
        device=0,
        verbose=False
    )

    annotated = frame.copy()
    detected = False

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            weapon_name = model.names[class_id]
            risk = risk_levels.get(weapon_name, "UNCLASSIFIED")

            detected = True

            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                (0, 0, 255),
                2
            )

            label = (
                f"{weapon_name} | "
                f"{confidence:.2f} | {risk}"
            )

            cv2.putText(
                annotated,
                label,
                (x1, max(y1 - 10, 25)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

    if detected:
        cv2.putText(
            annotated,
            "WEAPON DETECTION ALERT",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        if time.time() - last_alert > alert_cooldown:
            winsound.Beep(1000, 400)
            last_alert = time.time()

    else:
        cv2.putText(
            annotated,
            "NO WEAPON DETECTED",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Real-Time Weapon Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
