import cv2
from control.mouse_controller import (
    left_click,
    right_click,
    scroll_up,
    scroll_down,
)


class GestureController:

    def __init__(self):
        self.left_clicked = False
        self.right_clicked = False
        self.last_scroll_y = 0

    def handle(self, tracker, lmList, img):

        # Index finger
        index_x = lmList[8][1]
        index_y = lmList[8][2]

        # Thumb
        thumb_x = lmList[4][1]
        thumb_y = lmList[4][2]

        # Middle finger
        middle_x = lmList[12][1]
        middle_y = lmList[12][2]

        # Distance calculations
        left_distance = tracker.distance(
            (index_x, index_y),
            (thumb_x, thumb_y)
        )

        right_distance = tracker.distance(
            (thumb_x, thumb_y),
            (middle_x, middle_y)
        )

        # Display distances
        cv2.putText(
            img,
            f"L:{int(left_distance)}  R:{int(right_distance)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # ------------------------
        # LEFT CLICK
        # ------------------------
        if left_distance < 35:

            if not self.left_clicked:
                left_click()
                self.left_clicked = True

            cv2.putText(
                img,
                "LEFT CLICK",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        else:
            self.left_clicked = False

        # ------------------------
        # RIGHT CLICK
        # ------------------------
        if right_distance < 35:

            if not self.right_clicked:
                right_click()
                self.right_clicked = True

            cv2.putText(
                img,
                "RIGHT CLICK",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )

        else:
            self.right_clicked = False

        # ------------------------
        # SCROLL
        # ------------------------
        if self.last_scroll_y != 0:

            # Scroll Up
            if index_y < self.last_scroll_y - 30:

                scroll_up()

                cv2.putText(
                    img,
                    "SCROLL UP",
                    (20, 160),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 255, 0),
                    2
                )

            # Scroll Down
            elif index_y > self.last_scroll_y + 30:

                scroll_down()

                cv2.putText(
                    img,
                    "SCROLL DOWN",
                    (20, 160),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 255, 0),
                    2
                )

        self.last_scroll_y = index_y