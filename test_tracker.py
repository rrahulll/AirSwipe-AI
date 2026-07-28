import cv2
from control.hand_tracker import HandTracker
from control.mouse_controller import move_mouse
from control.gesture_controller import GestureController

# Initialize
tracker = HandTracker()
gesture = GestureController()

# Camera
cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()

    if not success:
        break

    # Mirror image
    img = cv2.flip(img, 1)

    # Detect hand
    tracker.findHands(img)

    # Get landmarks
    lmList = tracker.findPosition(img)

    if lmList:

        # Index finger tip
        x = lmList[8][1]
        y = lmList[8][2]

        # Camera size
        h, w, c = img.shape

        # Move mouse
        move_mouse(x, y, w, h)

        # Handle gestures (Left Click, Right Click)
        gesture.handle(tracker, lmList, img)

        # Draw cursor point
        cv2.circle(img, (x, y), 15, (0, 255, 0), cv2.FILLED)

        # Show coordinates
        cv2.putText(
            img,
            f"X:{x}  Y:{y}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # Display
    cv2.imshow("AirSwipe AI", img)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()