import cv2
import numpy as np

# Initialize webcam
cap = cv2.VideoCapture(0)

# Allow camera to warm up
print("Adjust yourself in front of the green cloth...")
cv2.waitKey(3000)

# Capture the background
print("Capturing background. Stay still...")
for i in range(60):  # Capture multiple frames for better background
    ret, background = cap.read()
background = cv2.flip(background, 1)  # Flip the background

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    # Flip the frame
    frame = cv2.flip(frame, 1)

    # Convert to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define green color range for chroma keying
    lower_green = np.array([35, 55, 55])  # Adjust based on your green cloth
    upper_green = np.array([85, 255, 255])

    # Create a mask for green color
    mask = cv2.inRange(hsv, lower_green, upper_green)

    # Refine mask (remove noise)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8))

    # Create inverse mask
    mask_inv = cv2.bitwise_not(mask)

    # Replace green areas with background
    background_part = cv2.bitwise_and(background, background, mask=mask)
    foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Combine both
    combined = cv2.addWeighted(background_part, 1, foreground_part, 1, 0)

    # Display output
    cv2.imshow("Invisible Cloak Effect", combined)

    # Break on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()


