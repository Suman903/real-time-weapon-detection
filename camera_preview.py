import cv2

for i in range(3):
    print(f"\nTesting Camera {i}...")

    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Camera unavailable")
        continue

    print(f"Camera {i} opened. Press N for next camera or Q to quit.")

    while True:
        ret, frame = cap.read()

        if ret and frame is not None:
            cv2.putText(
                frame, f"CAMERA INDEX: {i}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2
            )
            cv2.imshow("HP Webcam Identification", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('n'):
            break
        elif key == ord('q'):
            cap.release()
            cv2.destroyAllWindows()
            exit()

    cap.release()
    cv2.destroyAllWindows()

print("Camera testing completed.")
