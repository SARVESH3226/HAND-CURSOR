import cv2
import mediapipe as mp
import csv

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

label = input("Enter gesture label: ")

with open("gesture_data.csv", mode="a", newline="") as f:
    writer = csv.writer(f)

    print("Press 's' to save gesture sample")
    print("Press 'q' to quit")

    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            for handLms in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

                key = cv2.waitKey(1) & 0xFF

                if key == ord('s'):
                    row = []

                    # 🔥 IMPORTANT — RAW COORDINATES ONLY
                    for lm in handLms.landmark:
                        row.append(lm.x)
                        row.append(lm.y)

                    row.append(label)
                    writer.writerow(row)
                    print("Saved!")

                if key == ord('q'):
                    break

        cv2.imshow("Collect Data", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
