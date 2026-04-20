import cv2
import mediapipe as mp
import random
import time

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Finger tip landmarks
TIP_IDS = [4, 8, 12, 16, 20]

# Count fingers
def count_fingers(hand_landmarks, hand_label):
    fingers = []

    # Thumb (less strict)
    if hand_label == "Right":
        fingers.append(1 if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x else 0)
    else:
        fingers.append(1 if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x else 0)

    # Other fingers
    for tip_id in TIP_IDS[1:]:
        fingers.append(
            1 if hand_landmarks.landmark[tip_id].y <
            hand_landmarks.landmark[tip_id - 2].y else 0
        )

    return fingers

# Detect gesture
def get_rps_gesture(fingers):
    total = sum(fingers)

    if total == 0:
        return "Rock"
    elif total == 5:
        return "Paper"
    elif fingers[1] == 1 and fingers[2] == 1 and total <= 3:
        return "Scissors"
    else:
        return "Unknown"

# Computer move
def computer_choice():
    return random.choice(["Rock", "Paper", "Scissors"])

# Decide winner
def decide_winner(user, comp):
    if user == comp:
        return "Draw"
    elif (user == "Rock" and comp == "Scissors"):
         return "Rock Wins"
    elif (user == "Scissors" and comp == "Paper"):
         return "Scissors wins"
    elif (user == "Paper" and comp == "Rock"):
         return "Paper win"
    else:
        return "Computer Wins!"

# Initialize camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera not accessible")
    exit()

print("Press 's' to play | Press 'q' to quit")

user_move = "None"
comp_move = "None"
result = ""
last_play_time = 0

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    user_move = "None"

    if results.multi_hand_landmarks:
        for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
            hand_label = results.multi_handedness[idx].classification[0].label

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            fingers = count_fingers(hand_landmarks, hand_label)
            user_move = get_rps_gesture(fingers)

    key = cv2.waitKey(1)

    # Play with delay (avoid multiple triggers)
    if key == ord('s') and user_move != "Unknown":
        current_time = time.time()
        if current_time - last_play_time > 1:
            comp_move = computer_choice()
            result = decide_winner(user_move, comp_move)
            last_play_time = current_time

    # UI Background
    cv2.rectangle(frame, (0, 0), (450, 230), (0, 0, 0), -1)

    # Display text
    cv2.putText(frame, f"Your Move: {user_move}", (5, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(frame, f"Computer: {comp_move}", (5, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.putText(frame, f"Result: {result}", (5, 150),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    cv2.putText(frame, "Press 's' to play", (5, 190),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 0), 2)

    cv2.putText(frame, "Press 'q' to quit", (5, 220),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    cv2.imshow("Rock Paper Scissors - Hand Gesture", frame)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()