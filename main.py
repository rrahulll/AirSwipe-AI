import cv2
from control.hand_tracker import HandTracker
from control.mouse_controller import move_mouse
from control.gesture_controller import GestureController


class AirSwipeAI:

    def __init__(self):
        self.tracker = HandTracker()
        self.gesture = GestureController()
        self.cap = cv2.VideoCapture(0)

    def run(self):

        while True:

            success, img = self.cap.read()

            if not success:
                break

            img = cv2.flip(img, 1)

            self.tracker.findHands(img)

            lmList = self.tracker.findPosition(img)

            if lmList:

                x = lmList[8][1]
                y = lmList[8][2]

                h, w, c = img.shape

                move_mouse(x, y, w, h)

                self.gesture.handle(self.tracker, lmList, img)

                cv2.circle(img, (x, y), 15, (0, 255, 0), cv2.FILLED)

            cv2.putText(
                img,
                "AirSwipe AI Pro",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2
            )

            cv2.imshow("AirSwipe AI", img)

            if cv2.waitKey(1) & 0xFF == 27:
                break

        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    app = AirSwipeAI()
    app.run()