import cv2
import mediapipe as mp

mphands = mp.solutions.hands
hands = mphands.Hands(static_image_mode=True,
                      max_num_hands=2,
                      min_detection_confidence=0.8,
                      min_tracking_confidence=0.1)
mp_drawing = mp.solutions.drawing_utils


index = 1

frame = cv2.imread("C:\Users\guych\Desktop\IASouris\Collecteur\\film J1.m4v")

h, w, c = frame.shape

while True:
    framergb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(framergb)
    hand_landmarks = result.multi_hand_landmarks
    if hand_landmarks:
        for handLMs in hand_landmarks:
            print(len(hand_landmarks))
            x_max = 0
            y_max = 0
            x_min = w
            y_min = h
            for lm in handLMs.landmark:
                x, y = int(lm.x * w), int(lm.y * h)
                if x > x_max:
                    x_max = x
                if x < x_min:
                    x_min = x
                if y > y_max:
                    y_max = y
                if y < y_min:
                    y_min = y

            nom_main = "Main: " + str(index)
            cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
            cv2.putText(frame, nom_main, (x_min, y_min+10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255))
            mp_drawing.draw_landmarks(frame, handLMs, mphands.HAND_CONNECTIONS)

            index = index + 1
    cv2.imshow("Frame", frame)

    cv2.waitKey(1)