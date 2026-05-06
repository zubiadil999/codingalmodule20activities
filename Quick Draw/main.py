import cv2
import numpy as np

# Canvas setup: 512x512 black image
canvas = np.zeros((512, 512, 3), dtype=np.uint8)
drawing = False  # True if mouse is pressed


# Mouse callback function to draw
def draw_shape(event, x, y, flags, param):
    global drawing

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing == True:
            # Drawing white circles to create a line effect
            cv2.circle(canvas, (x, y), 5, (255, 255, 255), -1)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False


# Create a window and bind the function to it
cv2.namedWindow("Quick Draw Demo")
cv2.setMouseCallback("Quick Draw Demo", draw_shape)

print("Instructions:")
print("1. Click and drag to draw.")
print("2. Press 'c' to clear the canvas.")
print("3. Press 'q' to quit.")

while True:
    cv2.imshow("Quick Draw Demo", canvas)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):  # Quit
        break
    elif key == ord("c"):  # Clear canvas
        canvas[:] = 0

cv2.destroyAllWindows()
