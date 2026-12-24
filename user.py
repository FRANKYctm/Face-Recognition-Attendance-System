import os
import cv2
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from customtkinter import CTkImage
from PIL import Image

# Folder to store known face images
KNOWN_FACES_DIR = r"C:\Users\FRANKY\system\known_faces"

# Initialize attendance DataFrame and file
attendance_file = "attendance.csv"
try:
    attendance_df = pd.read_csv(attendance_file)
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])

# Globals
admin_tabs = []  # To keep track of tabs added after admin login

def load_known_faces():
    encodings = []
    names = []
    for filename in os.listdir(KNOWN_FACES_DIR):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            path = os.path.join(KNOWN_FACES_DIR, filename)
            image = face_recognition.load_image_file(path)
            encs = face_recognition.face_encodings(image)
            if encs:
                encodings.append(encs[0])
                names.append(os.path.splitext(filename)[0])
    return encodings, names

known_face_encodings, known_face_names = load_known_faces()

def mark_attendance(name):
    global attendance_df
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # If name has timestamp suffix, remove it here
    clean_name = name.split('_')[0]

    if not ((attendance_df["Name"] == clean_name) & (attendance_df["Date"] == date)).any():
        attendance_df.loc[len(attendance_df)] = [clean_name, date, time]
        attendance_df.to_csv(attendance_file, index=False)
        messagebox.showinfo("Attendance Marked", f"Attendance marked for {clean_name} at {time} on {date}.")
    else:
        messagebox.showinfo("Already Marked", f"{clean_name} already marked present today.")

def admin_login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Login Successful", "Welcome, Admin!")
        add_admin_tabs()
        add_register_student_tab()
        notebook.set("📊 View Attendance")
        username_entry.delete(0, 'end')
        password_entry.delete(0, 'end')
    else:
        messagebox.showerror("Login Failed", "Incorrect admin username or password.")

def logout():
    global admin_tabs

    confirm = messagebox.askyesno("Confirm Logout", "Are you sure you want to log out?")
    if not confirm:
        return  # Cancel logout if admin chooses 'No'

    # Remove admin-only tabs
    try:
        notebook.delete("📊 View Attendance")
    except:
        pass
    try:
        notebook.delete("➕ Register Student")
    except:
        pass

    admin_tabs.clear()

    # Reset the admin login tab
    reset_admin_login_tab()

    # Switch back to login tab
    notebook.set("🔐 Admin Login")

    messagebox.showinfo("Logged out", "You have been logged out successfully.")

def capture_attendance():
    global known_face_encodings, known_face_names
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        messagebox.showerror("Error", "Could not access the webcam.")
        return

    last_face_detected_time = datetime.now()

    while True:
        ret, frame = video_capture.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture video. Check your webcam.")
            break

        face_locations = face_recognition.face_locations(frame)
        face_encodings = face_recognition.face_encodings(frame, face_locations)

        if not face_locations:
            if datetime.now() - last_face_detected_time > timedelta(seconds=10):
                messagebox.showwarning("Warning", "No face detected for 10 seconds. Exiting.")
                break
            continue

        last_face_detected_time = datetime.now()

        for face_encoding in face_encodings:
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.5)
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)

            if matches and matches[best_match_index]:
                name = known_face_names[best_match_index]
                mark_attendance(name)
                messagebox.showinfo("Info", f"Attendance marked for {name}!")
                video_capture.release()
                cv2.destroyAllWindows()
                return
            else:
                messagebox.showinfo("Info", "Unrecognized face detected!")
                print("Unrecognized face detected!")
                video_capture.release()
                cv2.destroyAllWindows()
                return

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

def view_attendance():
    try:
        today_date = datetime.now().strftime("%Y-%m-%d")
        attendance_data = pd.read_csv(attendance_file)

        present_students = attendance_data[attendance_data["Date"] == today_date]["Name"].tolist()
        absent_students = [name for name in known_face_names if name not in present_students]

        messagebox.showinfo(
            "Attendance Records",
            f"Present Students:\n{', '.join(present_students) if present_students else 'None'}\n\n"
            f"Absent Students:\n{', '.join(absent_students) if absent_students else 'None'}"
        )

    except FileNotFoundError:
        messagebox.showinfo("Info", "Attendance file not found.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

def add_admin_tabs():
    global admin_tabs
    tab2 = notebook.add("📊 View Attendance")

    attendance_bg = Image.open(r"C:\Users\FRANKY\system\view.jpg")
    attendance_bg_ctk = CTkImage(light_image=attendance_bg, size=(1200, 600))
    bg_label = ctk.CTkLabel(tab2, image=attendance_bg_ctk, text="")
    bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

    ctk.CTkLabel(tab2, text="Click below to view today’s attendance", font=("Arial", 18, "bold")).place(relx=0.3, rely=0.2)
    view_attendance_btn = ctk.CTkButton(tab2, text="View Attendance", command=view_attendance, width=250, height=60)
    view_attendance_btn.place(relx=0.3, rely=0.3)

    logout_btn = ctk.CTkButton(tab2, text="Logout", command=logout, width=150, height=40)
    logout_btn.place(relx=0.85, rely=0.05)

    admin_tabs.append(tab2)
    return tab2

def add_register_student_tab():
    global admin_tabs
    tab3 = notebook.add("➕ Register Student")

    register_bg = Image.open(r"C:\Users\FRANKY\system\register.png")
    register_bg_ctk = CTkImage(light_image=register_bg, size=(1200, 600))
    bg_label = ctk.CTkLabel(tab3, image=register_bg_ctk, text="")
    bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

    ctk.CTkLabel(tab3, text="Enter Student Name:", font=("Arial", 18, "bold")).place(relx=0.3, rely=0.2)
    name_entry = ctk.CTkEntry(tab3, width=300, height=40)
    name_entry.place(relx=0.3, rely=0.3)
    register_btn = ctk.CTkButton(tab3, text="Capture Face & Register", command=lambda: register_student(name_entry), width=250, height=60)
    register_btn.place(relx=0.3, rely=0.4)

    logout_btn = ctk.CTkButton(tab3, text="Logout", command=logout, width=150, height=40)
    logout_btn.place(relx=0.85, rely=0.05)

    admin_tabs.append(tab3)
    return tab3

def reset_admin_login_tab():
    for widget in admin_login_tab.winfo_children():
        widget.destroy()

    ctk.CTkLabel(admin_login_tab, text="Admin Username:", font=("Arial", 18, "bold")).pack(pady=(20, 5))
    global username_entry
    username_entry = ctk.CTkEntry(admin_login_tab, width=300, height=40)
    username_entry.pack()

    ctk.CTkLabel(admin_login_tab, text="Admin Password:", font=("Arial", 18, "bold")).pack(pady=(10, 5))
    global password_entry
    password_entry = ctk.CTkEntry(admin_login_tab, show="*", width=300, height=40)
    password_entry.pack()

    login_button = ctk.CTkButton(admin_login_tab, text="Login",
                                 command=admin_login,
                                 width=250, height=60)
    login_button.pack(pady=(15, 5))

def register_student(name_entry):
    global known_face_encodings, known_face_names

    name = name_entry.get().strip()
    if not name:
        messagebox.showwarning("Input Error", "Please enter a student name.")
        return

    filename = f"{name}.jpg"
    filepath = os.path.join(KNOWN_FACES_DIR, filename)

    if os.path.exists(filepath):
        messagebox.showerror("Duplicate Name", f"A student with the name '{name}' is already registered.")
        return

    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        messagebox.showerror("Error", "Could not access the webcam.")
        return

    messagebox.showinfo("Instructions", "Press 'c' to capture the face. Make sure only one face is visible. Press 'q' to quit.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture video.")
            break

        cv2.imshow("Register Student - Press 'c' to capture, 'q' to quit", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('c'):
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            face_locations = face_recognition.face_locations(rgb_frame)
            face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

            if len(face_encodings) != 1:
                messagebox.showwarning("Face Detection Error", "Make sure exactly ONE face is visible in the camera.")
                continue

            new_encoding = face_encodings[0]
            if known_face_encodings:
                face_distances = face_recognition.face_distance(known_face_encodings, new_encoding)
                min_distance = np.min(face_distances)
                best_match_index = np.argmin(face_distances)

                # Adjust tolerance based on your needs
                if min_distance < 0.45:
                    matched_name = known_face_names[best_match_index]
                    messagebox.showerror("Duplicate Face Detected", 
                        f"This face is too similar to '{matched_name}' (distance = {min_distance:.2f}). Registration aborted.")
                    continue

            # Save image and encoding
            cv2.imwrite(filepath, frame)
            messagebox.showinfo("Success", f"Face registered for student: {name}")

            # Reload encodings
            known_face_encodings, known_face_names = load_known_faces()
            break

        elif key == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

# --- Main UI Setup ---

root = ctk.CTk()
root.geometry("1200x600")
root.title("Face Recognition Attendance System")

notebook = ctk.CTkTabview(root)
notebook.pack(fill="both", expand=True)

# Tab 1 - Start Attendance
tab1 = notebook.add("📷 Start Attendance")

bg1_img = Image.open(r"C:\Users\FRANKY\system\start.jpg")
bg1_ctk = CTkImage(light_image=bg1_img, size=(1200, 600))
bg1_label = ctk.CTkLabel(tab1, image=bg1_ctk, text="")
bg1_label.place(relx=0, rely=0, relwidth=1, relheight=1)

start_btn = ctk.CTkButton(tab1, text="Start Attendance", command=capture_attendance, width=250, height=60)
start_btn.place(relx=0.3, rely=0.3)

# ✅ Theme change function
def change_theme(choice):
    ctk.set_appearance_mode(choice)

# ✅ Theme label
theme_label = ctk.CTkLabel(tab1, text="Theme:")
theme_label.place(relx=0.80, rely=0.93, anchor="center")  # Bottom-right label

# ✅ Theme toggle menu
theme_toggle = ctk.CTkOptionMenu(
    master=tab1,
    values=["System", "Light", "Dark"],
    command=change_theme,
    width=140
)
theme_toggle.set("System")
theme_toggle.place(relx=0.89, rely=0.93, anchor="center")  # Next to label

# --- Tab 4: Admin Login ---
tab4 = notebook.add("🔐 Admin Login")
login_bg = Image.open(r"C:\Users\FRANKY\system\admin.png")
login_bg_ctk = CTkImage(light_image=login_bg, size=(1200, 600))
ctk.CTkLabel(tab4, image=login_bg_ctk, text="").place(relx=0, rely=0, relwidth=1, relheight=1)

ctk.CTkLabel(tab4, text="Admin Username:", font=("Arial", 18, "bold")).place(relx=0.3, rely=0.2)
username_entry = ctk.CTkEntry(tab4, width=300, height=40)
username_entry.place(relx=0.3, rely=0.3)

ctk.CTkLabel(tab4, text="Admin Password:", font=("Arial", 18, "bold")).place(relx=0.3, rely=0.4)
password_entry = ctk.CTkEntry(tab4, show="*", width=300, height=40)
password_entry.place(relx=0.3, rely=0.5)

ctk.CTkButton(tab4, text="Login", command=admin_login).place(relx=0.3, rely=0.6)


#reset_admin_login_tab()

# Tab Exit
tab_exit = notebook.add("🚪 Exit")
exit_bg = Image.open(r"C:\Users\FRANKY\system\exit.jpg")
exit_bg_ctk = CTkImage(light_image=exit_bg, size=(1200, 600))
exit_label = ctk.CTkLabel(tab_exit, image=exit_bg_ctk, text="")
exit_label.place(relx=0, rely=0, relwidth=1, relheight=1)

ctk.CTkLabel(tab_exit, text="Click the button below to exit the program", font=("Arial", 18, "bold")).place(relx=0.3, rely=0.2)
exit_btn = ctk.CTkButton(tab_exit, text="Exit Program", command=root.destroy, width=250, height=60)
exit_btn.place(relx=0.4, rely=0.3)

root.mainloop()
