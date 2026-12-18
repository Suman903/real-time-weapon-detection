import cv2

cap = cv2.VideoCapture(0, cv2.CAP_MSMF)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Camera not detected")
    exit()

print("Camera opened using MSMF")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Frame reading failed")
        break

    cv2.imshow("Camera Diagnostic", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
