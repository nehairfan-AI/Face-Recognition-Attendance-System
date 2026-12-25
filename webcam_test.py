import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True:
    ret, frame = cap.read()

    if ret:
        cv2.imshow("My Webcam", frame)
    else:
        print("No frame received")

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()