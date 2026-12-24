import os

# Load images from a folder and encode them
known_faces_dir = "known_faces"

for filename in os.listdir(known_faces_dir):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        image_path = os.path.join(known_faces_dir, filename)
        image = face_recognition.load_image_file(image_path)
        encoding = face_recognition.face_encodings(image)[0]
        known_face_encodings.append(encoding)
        # Use filename (without extension) as the name
        known_face_names.append(os.path.splitext(filename)[0])
        
print(f"Loaded encodings for {len(known_face_names)} faces.")
