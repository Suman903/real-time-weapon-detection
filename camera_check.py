import cv2

for i in range(3):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

    if cap.isOpened():
        ret, frame = cap.read()

        if ret and frame is not None:
            print(f"Camera {i}: WORKING | Resolution: {frame.shape}")
        else:
            print(f"Camera {i}: Cannot read frames")

    cap.release()
