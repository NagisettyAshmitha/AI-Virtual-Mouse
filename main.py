import time
import math
import cv2
import mediapipe as mp
import pyautogui as p

# ----------------------------
# 1. Mouse settings
# ----------------------------

p.PAUSE = 0.01
p.FAILSAFE = True

screen_w, screen_h = p.size()

# ----------------------------
# 2. Project settings
# ----------------------------

FRAME_W = 640
FRAME_H = 480

MARGIN = 60
SMOOTHING = 5

PINCH_THRESHOLD = 0.30
HOLD_TIME = 0.5

# ----------------------------
# 3. Hand tracking setup
# ----------------------------

mp_hands = mp.solutions.hands
draw = mp.solutions.drawing_utils

# ----------------------------
# 4. Variables
# ----------------------------

prev_x, prev_y = p.position()

left_start = None
mouse_down = False
right_latched = False
scroll_y = None

# ----------------------------
# 5. Helper functions
# ----------------------------

def distance(a, b, w, h):
    return math.hypot(
        (a.x - b.x) * w,
        (a.y - b.y) * h
    )


def clamp(value, low, high):
    return max(low, min(value, high))


# ----------------------------
# 6. Open webcam
# ----------------------------

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    cap.release()
    cap = cv2.VideoCapture(0)

if not cap.isOpened():
    cap.release()
    raise RuntimeError("Cannot open webcam")

cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_W)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_H)

print("AI Virtual Mouse started")
print("Press Q in the camera window to exit")

# ----------------------------
# 7. Main program
# ----------------------------

try:
    with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7
    ) as hands:

        while True:

            # Read webcam frame
            success, frame = cap.read()

            if not success:
                print("Cannot read camera frame")
                break

            # Mirror the webcam image
            frame = cv2.flip(frame, 1)

            h, w = frame.shape[:2]

            # Convert BGR to RGB
            rgb = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            # Detect hand
            result = hands.process(rgb)

            status = "Show your hand"

            if result.multi_hand_landmarks:

                hand = result.multi_hand_landmarks[0]
                lm = hand.landmark

                # Draw hand landmarks
                draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )

                # Calculate palm width
                palm = max(
                    distance(lm[5], lm[17], w, h),
                    1
                )

                # Thumb to index distance
                left_ratio = (
                    distance(lm[4], lm[8], w, h)
                    / palm
                )

                # Thumb to middle distance
                right_ratio = (
                    distance(lm[4], lm[12], w, h)
                    / palm
                )

                # Check raised fingers
                index_up = lm[8].y < lm[6].y
                middle_up = lm[12].y < lm[10].y

                # Detect pinch
                left_pinch = (
                    left_ratio < PINCH_THRESHOLD
                )

                right_pinch = (
                    right_ratio < PINCH_THRESHOLD
                )

                # ------------------------
                # LEFT CLICK RELEASE
                # ------------------------

                if not left_pinch:
                    if left_start is not None:

                        if mouse_down:
                            p.mouseUp()
                            mouse_down = False

                        elif not right_pinch:
                            p.click()

                        left_start = None

                # ------------------------
                # LEFT PINCH / DRAG
                # ------------------------

                if left_pinch and not right_pinch:

                    if left_start is None:
                        left_start = time.monotonic()

                    hold = (
                        time.monotonic() - left_start
                    )

                    if hold >= HOLD_TIME:

                        if not mouse_down:
                            p.mouseDown()
                            mouse_down = True

                        # Move while dragging
                        x = clamp(
                            lm[8].x * w,
                            MARGIN,
                            w - MARGIN
                        )

                        y = clamp(
                            lm[8].y * h,
                            MARGIN,
                            h - MARGIN
                        )

                        tx = (
                            (x - MARGIN)
                            * screen_w
                            / (w - 2 * MARGIN)
                        )

                        ty = (
                            (y - MARGIN)
                            * screen_h
                            / (h - 2 * MARGIN)
                        )

                        prev_x += (
                            tx - prev_x
                        ) / SMOOTHING

                        prev_y += (
                            ty - prev_y
                        ) / SMOOTHING

                        p.moveTo(
                            int(clamp(
                                prev_x, 0, screen_w - 1
                            )),
                            int(clamp(
                                prev_y, 0, screen_h - 1
                            ))
                        )

                        status = "Dragging"

                    else:
                        status = "Left pinch"

                    scroll_y = None

                # ------------------------
                # RIGHT CLICK
                # ------------------------

                elif right_pinch and not left_pinch:

                    if mouse_down:
                        p.mouseUp()
                        mouse_down = False

                    left_start = None

                    if not right_latched:
                        p.rightClick()
                        right_latched = True

                    status = "Right click"
                    scroll_y = None

                elif left_pinch and right_pinch:

                    if mouse_down:
                        p.mouseUp()
                        mouse_down = False

                    left_start = None
                    status = "Release pinch"
                    scroll_y = None

                # ------------------------
                # SCROLL
                # ------------------------

                elif index_up and middle_up:

                    y = lm[8].y * h

                    if scroll_y is not None:

                        delta = scroll_y - y

                        if abs(delta) >= 15:

                            if delta > 0:
                                p.scroll(1)
                            else:
                                p.scroll(-1)

                            scroll_y = y

                    else:
                        scroll_y = y

                    status = "Scrolling"

                # ------------------------
                # MOVE CURSOR
                # ------------------------

                elif index_up:

                    x = clamp(
                        lm[8].x * w,
                        MARGIN,
                        w - MARGIN
                    )

                    y = clamp(
                        lm[8].y * h,
                        MARGIN,
                        h - MARGIN
                    )

                    target_x = (
                        (x - MARGIN)
                        * screen_w
                        / (w - 2 * MARGIN)
                    )

                    target_y = (
                        (y - MARGIN)
                        * screen_h
                        / (h - 2 * MARGIN)
                    )

                    # Smooth cursor movement
                    prev_x += (
                        target_x - prev_x
                    ) / SMOOTHING

                    prev_y += (
                        target_y - prev_y
                    ) / SMOOTHING

                    p.moveTo(
                        int(clamp(
                            prev_x, 0, screen_w - 1
                        )),
                        int(clamp(
                            prev_y, 0, screen_h - 1
                        ))
                    )

                    status = "Moving"
                    scroll_y = None

                else:
                    status = "Idle"
                    scroll_y = None

                # Reset right click
                if not right_pinch:
                    right_latched = False

                # Draw control area
                cv2.rectangle(
                    frame,
                    (MARGIN, MARGIN),
                    (w - MARGIN, h - MARGIN),
                    (0, 255, 0),
                    2
                )

            else:

                # Release mouse if hand disappears
                if mouse_down:
                    p.mouseUp()
                    mouse_down = False

                left_start = None
                right_latched = False
                scroll_y = None

            # ------------------------
            # DISPLAY OUTPUT
            # ------------------------

            cv2.putText(
                frame,
                status,
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                "Press Q to exit",
                (15, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            cv2.imshow(
                "AI Virtual Mouse",
                frame
            )

            # Exit on Q
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:

    # Release mouse and camera
    if mouse_down:
        try:
            p.mouseUp(_pause=False)
        except p.FailSafeException:
            pass

    cap.release()
    cv2.destroyAllWindows()

    print("Project stopped")