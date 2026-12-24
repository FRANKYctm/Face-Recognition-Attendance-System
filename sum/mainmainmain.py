import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Initialize attendance DataFrame and file
attendance_file = "attendance.csv"
try:
    attendance_df = pd.read_csv(attendance_file)
    print("Loaded existing attendance file.")
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])
    print("No attendance file found. Created a new one.")

# Placeholder for known faces and names (Populate these!)
known_face_encodings = [
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\walter.jpg"))[0],
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\Tebogo.jpg"))[0]
]
known_face_names = ["walter", "Tebogo"]  # Add corresponding names here

# Load Haar cascades for detecting glasses, hats, or masks
# Manually specify path for Haar cascades
glasses_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_eye_tree_eyeglasses.xml')
hat_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_frontalface_alt.xml')  # Example for hat cascade

# If you want to check if the files are loaded correctly, you can do this:
if glasses_cascade.empty():
    print("Glasses Cascade file not loaded correctly.")
else:
    print("Glasses Cascade loaded.")

if hat_cascade.empty():
    print("Hat Cascade file not loaded correctly.")
else:
    print("Hat Cascade loaded.")


def mark_attendance(name):
    """
    Marks attendance for a recognized person.
    """
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    
    # Check if the person was already marked present today
    if not ((attendance_df["Name"] == name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        print(f"Attendance marked for {name} at {time} on {date}.")
    else:
        print(f"{name} already marked present today.")

def check_accessories(frame, face_location):
    """
    Checks if the face has glasses, a hat, or a mask.
    """
    top, right, bottom, left = face_location
    face_region = frame[top:bottom, left:right]

    # Convert to grayscale for accessory detection
    gray_face = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)

    # Detect glasses
    glasses = glasses_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect hat (adjust region if needed)
    hats = hat_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect mask (requires a specific model)
    masks = []  # Placeholder for mask detection

    # Notify user if any accessory is detected
    if len(glasses) > 0:
        print("Alert: Glasses detected. Please remove them.")
    if len(hats) > 0:
        print("Alert: Hat detected. Please remove it.")
    if len(masks) > 0:
        print("Alert: Mask detected. Please remove it.")

# Function to capture attendance
def capture_attendance():
    global last_face_detected_time
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Error: Could not access the webcam.")
        return False

    attendance_marked = False
    last_face_detected_time = datetime.now()

    print("Starting video capture for next student. Press 'q' to quit manually.")

    while True:
        # Capture a single frame from the webcam
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to capture video. Check your webcam.")
            break

        # Detect faces and encode them
        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame)

        # Check if any face is detected
        if face_locations:
            last_face_detected_time = datetime.now()  # Reset timer on face detection

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            # Find the closest match
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            # Check for accessories before marking attendance
            check_accessories(frame, face_location)

            # Mark attendance if the person is recognized
            if name != "Unknown":
                mark_attendance(name)import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Initialize attendance DataFrame and file
attendance_file = "attendance.csv"
try:
    attendance_df = pd.read_csv(attendance_file)
    print("Loaded existing attendance file.")
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])
    print("No attendance file found. Created a new one.")

# Placeholder for known faces and names (Populate these!)
known_face_encodings = [
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\walter.jpg"))[0],
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\Collin.jpg"))[0]
]
known_face_names = ["walter", "Collin"]  # Add corresponding names here

# Load Haar cascades for detecting glasses, hats, or masks
# Manually specify path for Haar cascades
glasses_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_eye_tree_eyeglasses.xml')
hat_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_frontalface_default.xml')  # Example for hat cascade

# If you want to check if the files are loaded correctly, you can do this:
if glasses_cascade.empty():
    print("Glasses Cascade file not loaded correctly.")
else:
    print("Glasses Cascade loaded.")

if hat_cascade.empty():
    print("Hat Cascade file not loaded correctly.")
else:
    print("Hat Cascade loaded.")


def mark_attendance(name):
    """
    Marks attendance for a recognized person.
    """
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    
    # Check if the person was already marked present today
    if not ((attendance_df["Name"] == name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        print(f"Attendance marked for {name} at {time} on {date}.")
    else:
        print(f"{name} already marked present today.")

def check_accessories(frame, face_location):
    """
    Checks if the face has glasses, a hat, or a mask.
    """
    top, right, bottom, left = face_location
    face_region = frame[top:bottom, left:right]

    # Convert to grayscale for accessory detection
    gray_face = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)

    # Detect glasses
    glasses = glasses_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect hat (adjust region if needed)
    hats = hat_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect mask (requires a specific model)
    masks = []  # Placeholder for mask detection

    # Notify user if any accessory is detected
    if len(glasses) > 0:
        print("Alert: Glasses detected. Please remove them.")
    if len(hats) > 0:
        print("Alert: Hat detected. Please remove it.")
    if len(masks) > 0:
        print("Alert: Mask detected. Please remove it.")

# Function to capture attendance
def capture_attendance():
    global last_face_detected_time
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Error: Could not access the webcam.")
        return False

    attendance_marked = False
    last_face_detected_time = datetime.now()

    print("Starting video capture for next student. Press 'q' to quit manually.")

    while True:
        # Capture a single frame from the webcam
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to capture video. Check your webcam.")
            break

        # Detect faces and encode them
        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame)

        # Check if any face is detected
        if face_locations:
            last_face_detected_time = datetime.now()  # Reset timer on face detection

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            # Find the closest match
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            # Check for accessories before marking attendance
            check_accessories(frame, face_location)

            # Mark attendance if the person is recognized
            if name != "Unknown":
                mark_attendance(name)
                attendance_marked = True
                break  # Exit the loop after marking attendance
            else:
                print("Alert: Unrecognized face detected!")

        # Break the main loop if attendance is marked
        if attendance_marked:
            print("Attendance marked. Proceeding to the next student.")
            break

        # Check if 20 seconds have passed without detecting a face
        if datetime.now() - last_face_detected_time > timedelta(seconds=12):
            print("No face detected for 12 seconds. Exiting.")
            break

        # Exit manually with 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Manual exit triggered.")
            break

    # Release the webcam and close OpenCV windows
    video_capture.release()
    cv2.destroyAllWindows()
    return attendance_marked

# Main loop for capturing multiple students
while True:
    face_detected = capture_attendance()
    if not face_detected:
        break

print("Attendance process completed.")
import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Initialize attendance DataFrame and file
attendance_file = "attendance.csv"
try:
    attendance_df = pd.read_csv(attendance_file)
    print("Loaded existing attendance file.")
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])
    print("No attendance file found. Created a new one.")

# Placeholder for known faces and names (Populate these!)
known_face_encodings = [
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\walter.jpg"))[0],
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\Collin.jpg"))[0]
]
known_face_names = ["walter", "Collin"]  # Add corresponding names here

# Load Haar cascades for detecting glasses, hats, or masks
# Manually specify path for Haar cascades
glasses_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_eye_tree_eyeglasses.xml')
hat_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_frontalface_default.xml')  # Example for hat cascade

# If you want to check if the files are loaded correctly, you can do this:
if glasses_cascade.empty():
    print("Glasses Cascade file not loaded correctly.")
else:
    print("Glasses Cascade loaded.")

if hat_cascade.empty():
    print("Hat Cascade file not loaded correctly.")
else:
    print("Hat Cascade loaded.")


def mark_attendance(name):
    """
    Marks attendance for a recognized person.
    """
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    
    # Check if the person was already marked present today
    if not ((attendance_df["Name"] == name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        print(f"Attendance marked for {name} at {time} on {date}.")
    else:
        print(f"{name} already marked present today.")

def check_accessories(frame, face_location):
    """
    Checks if the face has glasses, a hat, or a mask.
    """
    top, right, bottom, left = face_location
    face_region = frame[top:bottom, left:right]

    # Convert to grayscale for accessory detection
    gray_face = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)

    # Detect glasses
    glasses = glasses_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect hat (adjust region if needed)
    hats = hat_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect mask (requires a specific model)
    masks = []  # Placeholder for mask detection

    # Notify user if any accessory is detected
    if len(glasses) > 0:
        print("Alert: Glasses detected. Please remove them.")
    if len(hats) > 0:
        print("Alert: Hat detected. Please remove it.")
    if len(masks) > 0:
        print("Alert: Mask detected. Please remove it.")

# Function to capture attendance
def capture_attendance():
    global last_face_detected_time
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Error: Could not access the webcam.")
        return False

    attendance_marked = False
    last_face_detected_time = datetime.now()

    print("Starting video capture for next student. Press 'q' to quit manually.")

    while True:
        # Capture a single frame from the webcam
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to capture video. Check your webcam.")
            break

        # Detect faces and encode them
        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame)

        # Check if any face is detected
        if face_locations:
            last_face_detected_time = datetime.now()  # Reset timer on face detection

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            # Find the closest match
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            # Check for accessories before marking attendance
            check_accessories(frame, face_location)

            # Mark attendance if the person is recognized
            if name != "Unknown":
                mark_attendance(name)
                attendance_marked = True
                break  # Exit the loop after marking attendance
            else:
                print("Alert: Unrecognized face detected!")

        # Break the main loop if attendance is marked
        if attendance_marked:
            print("Attendance marked. Proceeding to the next student.")
            break

        # Check if 20 seconds have passed without detecting a face
        if datetime.now() - last_face_detected_time > timedelta(seconds=12):
            print("No face detected for 12 seconds. Exiting.")
            break

        # Exit manually with 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Manual exit triggered.")
            break

    # Release the webcam and close OpenCV windows
    video_capture.release()
    cv2.destroyAllWindows()
    return attendance_marked

# Main loop for capturing multiple students
while True:
    face_detected = capture_attendance()
    if not face_detected:
        break

print("Attendance process completed.")
import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Initialize attendance DataFrame and file
attendance_file = "attendance.csv"
try:
    attendance_df = pd.read_csv(attendance_file)
    print("Loaded existing attendance file.")
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])
    print("No attendance file found. Created a new one.")

# Placeholder for known faces and names (Populate these!)
known_face_encodings = [
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\walter.jpg"))[0],
    face_recognition.face_encodings(face_recognition.load_image_file(r"C:\Users\FRANKY\system\known_faces\Collin.jpg"))[0]
]
known_face_names = ["walter", "Collin"]  # Add corresponding names here

# Load Haar cascades for detecting glasses, hats, or masks
# Manually specify path for Haar cascades
glasses_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_eye_tree_eyeglasses.xml')
hat_cascade = cv2.CascadeClassifier(r'C:\Users\FRANKY\anaconda3\envs\attendance_system_env\lib\site-packages\cv2\data\haarcascade_frontalface_default.xml')  # Example for hat cascade

# If you want to check if the files are loaded correctly, you can do this:
if glasses_cascade.empty():
    print("Glasses Cascade file not loaded correctly.")
else:
    print("Glasses Cascade loaded.")

if hat_cascade.empty():
    print("Hat Cascade file not loaded correctly.")
else:
    print("Hat Cascade loaded.")


def mark_attendance(name):
    """
    Marks attendance for a recognized person.
    """
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    
    # Check if the person was already marked present today
    if not ((attendance_df["Name"] == name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        print(f"Attendance marked for {name} at {time} on {date}.")
    else:
        print(f"{name} already marked present today.")

def check_accessories(frame, face_location):
    """
    Checks if the face has glasses, a hat, or a mask.
    """
    top, right, bottom, left = face_location
    face_region = frame[top:bottom, left:right]

    # Convert to grayscale for accessory detection
    gray_face = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)

    # Detect glasses
    glasses = glasses_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect hat (adjust region if needed)
    hats = hat_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    # Detect mask (requires a specific model)
    masks = []  # Placeholder for mask detection

    # Notify user if any accessory is detected
    if len(glasses) > 0:
        print("Alert: Glasses detected. Please remove them.")
    if len(hats) > 0:
        print("Alert: Hat detected. Please remove it.")
    if len(masks) > 0:
        print("Alert: Mask detected. Please remove it.")

# Function to capture attendance
def capture_attendance():
    global last_face_detected_time
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Error: Could not access the webcam.")
        return False

    attendance_marked = False
    last_face_detected_time = datetime.now()

    print("Starting video capture for next student. Press 'q' to quit manually.")

    while True:
        # Capture a single frame from the webcam
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to capture video. Check your webcam.")
            break

        # Detect faces and encode them
        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame)

        # Check if any face is detected
        if face_locations:
            last_face_detected_time = datetime.now()  # Reset timer on face detection

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            # Find the closest match
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            # Check for accessories before marking attendance
            check_accessories(frame, face_location)

            # Mark attendance if the person is recognized
            if name != "Unknown":
                mark_attendance(name)
                attendance_marked = True
                break  # Exit the loop after marking attendance
            else:
                print("Alert: Unrecognized face detected!")

        # Break the main loop if attendance is marked
        if attendance_marked:
            print("Attendance marked. Proceeding to the next student.")
            break

        # Check if 20 seconds have passed without detecting a face
        if datetime.now() - last_face_detected_time > timedelta(seconds=12):
            print("No face detected for 12 seconds. Exiting.")
            break

        # Exit manually with 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Manual exit triggered.")
            break

    # Release the webcam and close OpenCV windows
    video_capture.release()
    cv2.destroyAllWindows()
    return attendance_marked

# Main loop for capturing multiple students
while True:
    face_detected = capture_attendance()
    if not face_detected:
        break

print("Attendance process completed.")

                attendance_marked = True
                break  # Exit the loop after marking attendance
            else:
                print("Alert: Unrecognized face detected!")

        # Break the main loop if attendance is marked
        if attendance_marked:
            print("Attendance marked. Proceeding to the next student.")
            break

        # Check if 20 seconds have passed without detecting a face
        if datetime.now() - last_face_detected_time > timedelta(seconds=12):
            print("No face detected for 12 seconds. Exiting.")
            break

        # Exit manually with 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Manual exit triggered.")
            break

    # Release the webcam and close OpenCV windows
    video_capture.release()
    cv2.destroyAllWindows()
    return attendance_marked

# Main loop for capturing multiple students
while True:
    face_detected = capture_attendance()
    if not face_detected:
        break

print("Attendance process completed.")
