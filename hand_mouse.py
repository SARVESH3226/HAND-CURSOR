import cv2
import time
import pyautogui
import mediapipe as mp
import joblib
pyautogui.FAILSAFE = False
class HandMouse:
    def __init__(self):
        print("Initializing Camera...")

        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            print("Camera failed to open")
            exit()

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

        print("Loading Models...")
        self.right_model = joblib.load("right_model.pkl")
        self.left_model = joblib.load("left_model.pkl")

        print("Initializing MediaPipe...")

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.drawer = mp.solutions.drawing_utils

        self.screen_w, self.screen_h = pyautogui.size()

        self.last_action_time = 0
        self.dragging = False

        print("System Ready 🚀")

    # Right hand actions
    def handle_right_hand(self, prediction, x, y):

        if prediction == "left_click":
            pyautogui.click(button="left")

        elif prediction == "right_click":
            pyautogui.click(button="right")

        elif prediction == "double_click":
            pyautogui.doubleClick()

        elif prediction == "drag":
            if not self.dragging:
                pyautogui.mouseDown()
                self.dragging = True

        elif prediction == "volume_up":
            pyautogui.press("volumeup")

        elif prediction == "volume_down":
            pyautogui.press("volumedown")

        elif prediction == "mute":
            pyautogui.press("volumemute")

        elif prediction == "scroll_up":
            pyautogui.scroll(80)

        elif prediction == "scroll_down":
            pyautogui.scroll(-80)

    # Left hand actions
    def handle_left_hand(self, prediction):

        if prediction == "switch_app":
            pyautogui.hotkey("alt", "tab")

        elif prediction == "minimize":
            pyautogui.hotkey("win", "down")

        elif prediction == "maximize":
            pyautogui.hotkey("win", "up")

        elif prediction == "screenshot":
            pyautogui.screenshot("capture.png")

        elif prediction == "play_pause":
            pyautogui.press("playpause")

        elif prediction == "presentation_next":
            pyautogui.press("right")

        elif prediction == "presentation_previous":
            pyautogui.press("left")

    def run(self):

        while True:
            ret, frame = self.cap.read()
            if not ret:
                continue

            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb)

            if results.multi_hand_landmarks and results.multi_handedness:

                for lm, handedness in zip(
                        results.multi_hand_landmarks,
                        results.multi_handedness):

                    hand_label = handedness.classification[0].label

                    self.drawer.draw_landmarks(
                        frame, lm, self.mp_hands.HAND_CONNECTIONS
                    )

                    # 🔥 USE RAW COORDINATES (MATCH TRAINING)
                    import math
                    points = []
                    for p in lm.landmark:
                        points.append([p.x, p.y])
                    wrist = points[0]
                    translated = []
                    for p in points:
                        translated.append([p[0] - wrist[0], p[1] - wrist[1]])
                    middle_tip = points[12]
                    hand_size = math.dist(wrist, middle_tip)
                    landmarks = []
                    for p in translated:
                        landmarks.append(p[0] / hand_size)
                        landmarks.append(p[1] / hand_size)
                    # Choose correct model
                    if hand_label == "Right":
                        prediction = self.right_model.predict([landmarks])[0]
                    else:
                        prediction = self.left_model.predict([landmarks])[0]

                    # Display prediction
                    cv2.putText(frame,
                                f"{hand_label}: {prediction}",
                                (10, 50 if hand_label == "Right" else 100),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                1,
                                (0, 255, 255),
                                2)

                    # Cursor position from index tip
                    x = int(lm.landmark[8].x * self.screen_w)
                    y = int(lm.landmark[8].y * self.screen_h)

                    # RIGHT HAND
                    if hand_label == "Right":

                        # MOVE = no cooldown (smooth)
                        if prediction == "move":
                            pyautogui.moveTo(x, y)

                        elif time.time() - self.last_action_time > 0.6:
                            self.handle_right_hand(prediction, x, y)
                            self.last_action_time = time.time()

                    # LEFT HAND
                    else:
                        if time.time() - self.last_action_time > 0.6:
                            self.handle_left_hand(prediction)
                            self.last_action_time = time.time()

                    # Release drag when not drag gesture
                    if prediction != "drag" and self.dragging:
                        pyautogui.mouseUp()
                        self.dragging = False

            cv2.imshow("Dual-Hand AI Gesture Control", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    HandMouse().run()
