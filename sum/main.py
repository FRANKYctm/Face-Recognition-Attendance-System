# Imports
import face_recognition
import cv2
import numpy as np
import pandas as pd
from datetime import datetime

# Initialize attendance file
attendance_file = "attendance.csv"

# Load known face encodings and names
known_face_encodings = []
known_face_names = []

# Check if CSV exists; if not, create it with necessary headers
try:
    attendance_df = pd.read_csv(attendance_file)
except FileNotFoundError:
    attendance_df = pd.DataFrame(columns=["Name", "Date", "Time"])
    attendance_df.to_csv(attendance_file, index=False)
