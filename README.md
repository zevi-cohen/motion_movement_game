# 🏃 MediaPipe Motion Controller for Endless Runner Games

A computer vision-based motion control system that allows players to control endless runner games using real-time body movements captured through a webcam.

The software uses **MediaPipe Pose Estimation** to track player movements and translate physical actions into keyboard controls, allowing games such as **Temple Run** and **Subway Surfers** to be played hands-free.

By turning traditional gameplay into a full-body experience, this project provides a fun and active way to play popular games while incorporating exercise and movement into the experience. The system works particularly well with Temple Run due to its simple movement-based controls and lower frequency of actions compared to games such as Subway Surfers. The longer intervals between actions, such as jumping and directional changes, allow the pose detection system more time to recognise larger body movements and translate them into accurate game controls.

## Demo

![Gameplay Demo](assets/demo.gif)


## ✨ Features

- Real-time human pose detection using MediaPipe
- Webcam-based player controls
- Jump, Duck, move left, and move right using body movements
- Endless runner gameplay mechanics


## 🧠 How It Works

The system uses **MediaPipe Pose**, Google's machine learning framework for detecting human body landmarks.

The webcam captures the player's movements and MediaPipe identifies key body landmarks. These landmarks are processed by the program and converted into keyboard inputs that control the game.

## 🎮 How to Use

1. Open the game you want to play (for example, Temple Run) in a browser tab and have it ready on the start screen.
2. Run the program.
3. Once the pose detection system is active, it will take a few seconds to load and calibrate your starting position, when this is done you will get a message calibrated complete printed. 
4. Press play on the game and begin using body movements to control the character.

For the best experience, it is recommended to use split-screen mode if you have a larger monitor. This allows you to keep the game visible while also monitoring the pose detection window.

## ⛔ Closing the Program

To safely stop the program, select the camera feed window and press **Q** on the keyboard. This will trigger the program to exit and release the webcam connection.

## ⚠️ Notes and Troubleshooting

- Large body movements are interpreted as keyboard inputs. If you notice your computer behaving unexpectedly or navigating away from the game window, avoid making large movements while the game window is not active.
- Make sure the game window is selected before playing, as detected movements trigger keyboard arrow presses.
- Good lighting and keeping your full body visible to the webcam will improve movement detection accuracy.

## 🕹️ Controls

| Body Movement | Keyboard Input | Game Action     |
|---------------|----------------|-----------------|
| Jump          | Up Arrow       | Jump            |
| Duck/Squat    | Down Arrow     | Duck/Slide/Roll |
| Step left     | Left Arrow     | Move left       |
| Step right    | Right Arrow    | Move right      |

The detected pose coordinates are continuously analysed to determine the player's intended movement.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

## 📂 Project Structure
```
    pose_landmarker
    ├── assets
    │    └── demo.gif 
    ├── models
    │    └── pose_landmarker_lite.task 
    ├── main.py
    ├── requirements.txt # Python dependencies
    └── README.md
```

## ⚙️ Installation

### 1. Clone the repository:

```bash
git clone https://github.com/zevi-cohen/pose_landmarker.git
```
### 2. Navigate into the project folder:
```bash
 cd pose_landmarker
 ```    
### 3. Install dependencies:
```bash
pip install -r requirements.txt
```
### 4. Run the game:
```bash
python main.py
```

## 📋 Requirements
- Python 3.10+
- Webcam
- Good lighting conditions for accurate pose detection


## 🚀 Future Improvements

Possible improvements:

- Improve pose recognition accuracy
- Add multiplayer mode
- Track user movements to estimated calories burned
- Add optional Score tracker with leaderboard 
- Deploy as a browser-based game 
- Build a custom endless runner game


## 🎯 Learning Outcomes

This project helped explore:

- Real-time computer vision
- Human pose estimation
- Machine learning-powered interaction
- Game development with Python
- Processing live webcam data
- Translating ML outputs into user experiences


## ‍💻 Author

Zevi Cohen

LinkedIn: https://www.linkedin.com/in/zevicohen

