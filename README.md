# 🎮 AI Rock Paper Scissors Game

A real-time **Rock-Paper-Scissors game** using **Image Processing and Hand Gesture Recognition**.
This project uses a webcam to detect hand gestures and allows the user to play against the computer.

---

## 🚀 Features

* ✋ Real-time hand gesture detection
* 🎥 Webcam-based interaction
* 🧠 Gesture classification (Rock, Paper, Scissors)
* 🤖 Play against computer
* 🖥 Live result display
* ⚡ Fast and responsive using MediaPipe

---

## 🛠️ Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy

---

## 📂 Project Structure

```
rock-paper-scissors-ai/
│
├── src/
│   ├── main.py
│   ├── game_logic.py
│   └── utils/
│       └── gesture.py
│
├── assets/
├── models/
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/rock-paper-scissors-ai.git
cd rock-paper-scissors-ai
```

---

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
```

---

### 3. Install dependencies

```
python3 -m pip install -r requirements.txt
```

---

### 4. Run the project

```
python3 -m src.main
```

---

## 🎮 How to Play

1. Run the program
2. Show your hand gesture in front of the webcam
3. The system detects:

   * ✊ Rock
   * ✋ Paper
   * ✌️ Scissors
4. The computer generates its move
5. Winner is displayed on screen

---

## 🧠 Working Principle

* OpenCV captures live video from webcam
* MediaPipe detects hand landmarks
* Finger positions are analyzed
* Gesture is classified using rule-based logic
* Game logic determines the winner

---

## ⚠️ Limitations

* Requires good lighting conditions
* Accuracy depends on hand visibility
* Rule-based (not deep learning model)

---

## 🚀 Future Improvements

* 🤖 Deep Learning (CNN-based gesture classification)
* 🎨 Improved UI/UX
* 🔊 Sound effects
* 👥 Multiplayer mode

---

## 📄 License

This project is for educational purposes.

---

## 👨‍💻 Author

**Aniket Sharma**
G D Goenka University

---

## ⭐ Show Your Support

If you like this project, give it a ⭐ on GitHub!
