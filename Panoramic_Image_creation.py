import cv2
import numpy as np

cap = cv2.VideoCapture(1)
captured_images = []

print("Press 's' to take a screenshot, 'q' to quit and stitch images.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame from webcam.")
        break

    cv2.imshow("Live Video", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        captured_images.append(frame.copy())
        print(f"Captured frame {len(captured_images)}")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Create stitcher
stitcher = cv2.Stitcher_create()
(status, stitched) = stitcher.stitch(captured_images)

if status == cv2.STITCHER_OK:
  #Cropping image in 1:3
    h, w = stitched.shape[:2]
    new_h = w // 3  # final height = 1/3 of width

    # if new_h <= h:  # crop only if image is tall enough
    #     y_start = (h - new_h) // 2  # center crop
    #     cropped = stitched[y_start:y_start+new_h, :] #we are changing height from y_start to y_start + new_h and ':' this means we are keeping all column constant
    # else:
    #     print("Warning: stitched image is not wide enough for 1:3 crop.")
    cropped = stitched

    # Save and display
    cv2.imwrite("image/panaroma/first.jpg", cropped)
    cv2.imshow("Panorama 1:3", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Stitching failed. Error code:", status)
