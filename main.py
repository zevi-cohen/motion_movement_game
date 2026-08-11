# from mediapipe.tasks import python
# from mediapipe.tasks.python import vision
import pyautogui
import mediapipe as mp
import cv2
import time
import threading

press_lock = threading.Lock()

BUTTON_COOLDOWN = 1.5
STEP_THRESHOLD = 0.15

detection_in_flight = False
calculating_an_average = False

right_key_last_press = 0
left_key_last_press = 0
up_key_last_press = 0
down_key_last_press = 0


BaseOptions = mp.tasks.BaseOptions
PoseLandmarker = mp.tasks.vision.PoseLandmarker
PoseLandmarkerOptions = mp.tasks.vision.PoseLandmarkerOptions
PoseLandmarkerResult = mp.tasks.vision.PoseLandmarkerResult
VisionRunningMode = mp.tasks.vision.RunningMode

left_shoulder_starting_positions_y = []
left_shoulder_starting_positions_x = []
right_shoulder_starting_positions_y = []
right_shoulder_starting_positions_x = []


left_shoulder_base_position_y = None
left_shoulder_base_position_x = None
right_shoulder_base_position_y = None
right_shoulder_base_position_x = None
center_torso_base_position_x = None
center_torso_base_position_y = None


# Create a pose landmarker instance with the live stream mode:q
def process_frame(result: PoseLandmarkerResult, output_image: mp.Image, timestamp_ms: int):

    with press_lock:

        global left_shoulder_base_position_y
        global left_shoulder_base_position_x
        global right_shoulder_base_position_y
        global right_shoulder_base_position_x
        global center_torso_base_position_x
        global center_torso_base_position_y

        global right_key_last_press
        global left_key_last_press
        global up_key_last_press
        global down_key_last_press

        global detection_in_flight
        global calculating_an_average

        if not result.pose_landmarks:
            detection_in_flight = False
            return

        pose = result.pose_landmarks[0]
        left_shoulder = pose[11]
        right_shoulder = pose[12]


        if left_shoulder.visibility < 0.9 or right_shoulder.visibility < 0.9:
            detection_in_flight = False
            return

        if calculating_an_average:

            left_shoulder_starting_positions_y.append(left_shoulder.y)
            left_shoulder_starting_positions_x.append(left_shoulder.x)
            right_shoulder_starting_positions_x.append(right_shoulder.x)
            right_shoulder_starting_positions_y.append(right_shoulder.y)

            if len(left_shoulder_starting_positions_x) == 30:

                left_shoulder_base_position_y = sum(left_shoulder_starting_positions_y) / len(left_shoulder_starting_positions_y)
                left_shoulder_base_position_x = sum(left_shoulder_starting_positions_x) / len(left_shoulder_starting_positions_x)
                right_shoulder_base_position_y = sum(right_shoulder_starting_positions_y) / len(right_shoulder_starting_positions_y)
                right_shoulder_base_position_x = sum(right_shoulder_starting_positions_x) / len(right_shoulder_starting_positions_x)
                center_torso_base_position_x = (left_shoulder_base_position_x + right_shoulder_base_position_x) / 2
                center_torso_base_position_y = (left_shoulder_base_position_y + right_shoulder_base_position_y) / 2

                print("Calibration complete.")
                calculating_an_average = False

        else:

            torso_center_x = (left_shoulder.x + right_shoulder.x) / 2
            torso_center_y = (left_shoulder.y + right_shoulder.y) / 2

            # number means has the shoulder moved down by more than x% of the screen height
            if torso_center_y > center_torso_base_position_y + 0.30:
                if time.time() - down_key_last_press >= BUTTON_COOLDOWN:
                    pyautogui.press('down')
                    print("Ducking -", "Time stamp:", timestamp_ms, "lag:", int(time.time()*1000) - timestamp_ms)
                    down_key_last_press = time.time()

            elif torso_center_y < center_torso_base_position_y - 0.15:
                if time.time() - up_key_last_press >= BUTTON_COOLDOWN:
                    pyautogui.press('up')
                    print("Jumping -", "Time stamp:", timestamp_ms, "lag:", int(time.time()*1000) - timestamp_ms)
                    up_key_last_press = time.time()

            elif torso_center_x - center_torso_base_position_x > STEP_THRESHOLD:
                if time.time() - left_key_last_press >= BUTTON_COOLDOWN:
                    pyautogui.press('left')
                    print("Stepped left -", "Time stamp:", timestamp_ms, "lag:", int(time.time()*1000) - timestamp_ms)
                    center_torso_base_position_x = torso_center_x
                    left_key_last_press = time.time()

            elif center_torso_base_position_x - torso_center_x > STEP_THRESHOLD:
                if time.time() - right_key_last_press >= BUTTON_COOLDOWN:
                    pyautogui.press('right')
                    print("Stepped right -", "Time stamp:", timestamp_ms, "lag:", int(time.time()*1000) - timestamp_ms)
                    center_torso_base_position_x = torso_center_x
                    right_key_last_press = time.time()

    detection_in_flight = False



options = PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="models/pose_landmarker_lite.task"),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=process_frame)



with PoseLandmarker.create_from_options(options) as landmarker:
    # Open the default camera
    cam = cv2.VideoCapture(0)
    # frame_count = 0
    LAST_FRAME_PROCESSED = 0

    while cam.isOpened():
        success, frame = cam.read()

        if not success:
            print("Ignoring empty camera frame.")
            continue


        # Display the captured frame
        cv2.imshow('Webcam', frame)

        if len(left_shoulder_starting_positions_x) < 30:
            calculating_an_average = True

        if not detection_in_flight:
            detection_in_flight = True
            # Convert the numpy array from BGR to RGB (mp_image cant process BGR)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            frame_timestamp_ms = int(time.time() * 1000)
            landmarker.detect_async(mp_image, frame_timestamp_ms)
            LAST_FRAME_PROCESSED = time.time()

        # Press 'q' to exit the loop
        if cv2.waitKey(1) == ord('q'):
            break


# Release the capture and writer objects
cam.release()
cv2.destroyAllWindows()
