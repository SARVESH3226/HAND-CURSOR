import cv2
import time
import pyautogui
import mediapipe as mp
import joblib
import numpy as np

pyautogui.FAILSAFE = False

print("Loading Models...")

right_model = joblib.load("right_model.pkl")
left_model = joblib.load("left_model.pkl")

print("Models Loaded")

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

drawer = mp.solutions.drawing_utils

screen_w, screen_h = pyautogui.size()

last_action_time = 0
dragging = False

print("System Ready")

while True:

    ret, frame = cap.read()

    if not ret:
        continue

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks and results.multi_handedness:

        for lm, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness):

            hand_label = handedness.classification[0].label

            drawer.draw_landmarks(frame, lm, mp_hands.HAND_CONNECTIONS)

            landmarks = []

            for point in lm.landmark:
                landmarks.append(point.x)
                landmarks.append(point.y)

            landmarks = np.array(landmarks).reshape(21, 2)

            wrist = landmarks[0]
            translated = landmarks - wrist

            middle_tip = landmarks[12]

            hand_size = np.linalg.norm(wrist - middle_tip)

            if hand_size == 0:
                continue

            normalized = translated / hand_size

            features = normalized.flatten().reshape(1, -1)

            if hand_label == "Right":
                prediction = right_model.predict(features)[0]
            else:
                prediction = left_model.predict(features)[0]

            cv2.putText(
                frame,
                f"{hand_label} : {prediction}",
                (10, 50 if hand_label == "Right" else 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2
            )

            x = int(lm.landmark[8].x * screen_w)
            y = int(lm.landmark[8].y * screen_h)

            # RIGHT HAND
            if hand_label == "Right":

                if prediction == "move":
                    pyautogui.moveTo(x, y)

                elif time.time() - last_action_time > 0.6:

                    if prediction == "left_click":
                        pyautogui.click()

                    elif prediction == "right_click":
                        pyautogui.click(button="right")

                    elif prediction == "double_click":
                        pyautogui.doubleClick()

                    elif prediction == "drag":
                        pyautogui.mouseDown()
                        dragging = True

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

                    last_action_time = time.time()

            # LEFT HAND
            else:

                if time.time() - last_action_time > 0.6:

                    if prediction == "switch_app":
                        pyautogui.hotkey("alt","tab")

                    elif prediction == "minimize":
                        pyautogui.hotkey("win","down")

                    elif prediction == "maximize":
                        pyautogui.hotkey("win","up")

                    elif prediction == "screenshot":
                        pyautogui.screenshot("capture.png")

                    elif prediction == "play_pause":
                        pyautogui.press("playpause")

                    elif prediction == "presentation_next":
                        pyautogui.press("right")

                    elif prediction == "presentation_previous":
                        pyautogui.press("left")

                    last_action_time = time.time()

            if prediction != "drag" and dragging:
                pyautogui.mouseUp()
                dragging = False

    cv2.imshow("AI Gesture Control System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
