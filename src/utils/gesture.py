import mediapipe as mp

mp_hands = mp.solutions.hands

tip_ids = [4, 8, 12, 16, 20]

def get_gesture(lm_list):
    fingers = []

    # Thumb
    if lm_list[tip_ids[0]][1] > lm_list[tip_ids[0] - 1][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for i in range(1, 5):
        if lm_list[tip_ids[i]][2] < lm_list[tip_ids[i] - 2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    if fingers == [0, 0, 0, 0, 0]:
        return "Rock"
    elif fingers == [1, 1, 1, 1, 1]:
        return "Paper"
    elif fingers == [0, 1, 1, 0, 0]:
        return "Scissors"
    else:
        return "Unknown"