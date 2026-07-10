import cv2
import torch
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

video = r"C:\Users\user\Downloads\car_race.mp4"
capture = cv2.VideoCapture(video)

if not capture.isOpened():
    print("Error: Could not open video file.")
    exit()

cv2.namedWindow("OBJECT TRACKING", cv2.WINDOW_NORMAL)
cv2.resizeWindow("OBJECT TRACKING", 800, 600)

while capture.isOpened():
    ret, frame = capture.read()
    if not ret:
        break

    results = model(frame)

    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = box.conf[0].item()
            cls = int(box.cls[0].item())
            label = f"{model.names[cls]}: {conf:.2f}"


            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)


    cv2.imshow(" OBJECT TRACKING", frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


capture.release()
cv2.destroyAllWindows()
