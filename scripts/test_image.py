import cv2

from config import load_config

cfg = load_config()
robot_ip = cfg["robot"]["ip"]

# Stream URL
camera_port = ":8554"
rtsp_url = f"rtsp://{robot_ip}{camera_port}/test?tcp"

cap = cv2.VideoCapture(rtsp_url)
try:
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        cv2.imshow("D1 Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
