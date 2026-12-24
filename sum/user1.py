import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from tkinter import Tk, Button, Label, filedialog, messagebox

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
known_face_names = ["walter", "Collin"]

# Update these paths with the correct paths to your cascade files
glasses_cascade_path = r'C:\Users\FRANKY\AppData\Local\Programs\Python\mahlasi\env\Lib\site-packages\cv2\data\haarcascade_eye_tree_eyeglasses.xml'
hat_cascade_path = r'C:\Users\FRANKY\AppData\Local\Programs\Python\mahlasi\env\Lib\site-packages\cv2\data\haarcascade_frontalface_default.xml'

# Load Haar cascades for detecting glasses and hats
glasses_cascade = cv2.CascadeClassifier(glasses_cascade_path)
hat_cascade = cv2.CascadeClassifier(hat_cascade_path)

# Check if the cascades are loaded properly
if glasses_cascade.empty() or hat_cascade.empty():
    print("Error loading cascade files!")
else:
    print("Cascade files loaded successfully!")

def mark_attendance(name):
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    
    if not ((attendance_df["Name"] == name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        print(f"Attendance marked for {name} at {time} on {date}.")
    else:
        print(f"{name} already marked present today.")

def check_accessories(frame, face_location):
    top, right, bottom, left = face_location
    face_region = frame[top:bottom, left:right]
    gray_face = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)

    glasses = glasses_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)
    hats = hat_cascade.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)

    if len(glasses) > 0:
        print("Alert: Glasses detected. Please remove them.")
    if len(hats) > 0:
        print("Alert: Hat detected. Please remove it.")

def capture_attendance():
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        messagebox.showerror("Error", "Could not access the webcam.")
        return

    attendance_marked = False
    last_face_detected_time = datetime.now()

    while True:
        ret, frame = video_capture.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture video. Check your webcam.")
            break

        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame)

        if face_locations:
            last_face_detected_time = datetime.now()

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            check_accessories(frame, face_location)

            if name != "Unknown":
                mark_attendance(name)
                attendance_marked = True
                break
            else:
                print("Alert: Unrecognized face detected!")

        if attendance_marked:
            messagebox.showinfo("Info", "Attendance marked successfully!")
            break

        if datetime.now() - last_face_detected_time > timedelta(seconds=12):
            messagebox.showwarning("Warning", "No face detected for 12 seconds. Exiting.")
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Manual exit triggered.")
            break

    video_capture.release()
    cv2.destroyAllWindows()

def view_attendance():
    try:
        attendance_data = pd.read_csv(attendance_file)
        if attendance_data.empty:
            messagebox.showinfo("Info", "No attendance records found.")
        else:
            present_students = attendance_data[attendance_data['Date'] == datetime.now().strftime("%Y-%m-%d")]
            present_names = present_students['Name'].tolist()
            absent_names = [name for name in known_face_names if name not in present_names]
            message = f"Present: {', '.join(present_names)}\nAbsent: {', '.join(absent_names)}"
            messagebox.showinfo("Attendance Log", message)
    except FileNotFoundError:
        messagebox.showinfo("Info", "Attendance file not found.")

# UI Setup
def setup_ui():
    root = Tk()
    root.title("Face Recognition Attendance System")
    root.geometry("400x300")

    Label(root, text="Face Recognition Attendance System", font=("Arial", 16)).pack(pady=20)

    Button(root, text="Start Attendance", font=("Arial", 14), command=capture_attendance).pack(pady=10)
    Button(root, text="View Attendance", font=("Arial", 14), command=view_attendance).pack(pady=10)
    Button(root, text="Exit", font=("Arial", 14), command=root.destroy).pack(pady=10)

    root.mainloop()

# Start the application
if __name__ == "__main__":
    setup_ui()
