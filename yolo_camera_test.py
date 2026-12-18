import cv2
import torch
from ultralytics import YOLO

print("GPU:", torch.cuda.get_device_name(0))

model = YOLO("yolo11n.pt")

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Cannot open HP webcam")
    exit()

print("YOLO webcam detection started.")
print("Press Q to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read camera frame")
        break

    results = model.predict(
        frame,
        device=0,
        conf=0.35,
        verbose=False
    )

    annotated_frame = results[0].plot()

    cv2.imshow("YOLO Live Detection - HP Webcam", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
