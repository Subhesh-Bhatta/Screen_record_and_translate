import dxcam
import cv2

camera = dxcam.create(output_idx=0)
camera.start(target_fps=10)

while True:
    frame = camera.get_latest_frame()

    if frame is None:
        continue

    cv2.imshow("Screen Capture", frame)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

camera.stop()
cv2.destroyAllWindows()