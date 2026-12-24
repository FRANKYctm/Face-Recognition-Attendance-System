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

# Open the webcam
video_capture = cv2.VideoCapture(0)
if not video_capture.isOpened():
    print("Error: Could not access the webcam.")
    exit()

attendance_marked = False
last_face_detected_time = datetime.now()

print("Starting video capture. Press 'q' to quit manually.")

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

        # Mark attendance if the person is recognized
        if name != "Unknown":
            mark_attendance(name)
            attendance_marked = True
            break  # Exit the loop after marking attendance
        else:
            # Alert for unrecognized face
            print("Alert: Unrecognized face detected!")

    # Break the main loop if attendance is marked
    if attendance_marked:
        print("Attendance marked. Exiting program.")
        break

    # Check if 10 seconds have passed without detecting a face
    if datetime.now() - last_face_detected_time > timedelta(seconds=10):
        print("No face detected for 10 seconds. Exiting program.")
        break

    # Display the video feed
    cv2.imshow("Video", frame)

    # Exit manually with 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Manual exit triggered.")
        break

# Release the webcam and close OpenCV windows
video_capture.release()
cv2.destroyAllWindows()
