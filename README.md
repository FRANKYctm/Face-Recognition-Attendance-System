# Face Recognition Attendance Management System

## Overview

The Face Recognition Attendance Management System is a Python-based application developed to automate student attendance tracking using facial recognition technology.

The system uses computer vision and facial recognition techniques to identify registered individuals and support attendance recording.

It aims to reduce manual attendance management, improve record organization, and demonstrate the practical application of artificial intelligence in educational environments.

## Project Objectives

- Automate student attendance tracking.
- Apply facial recognition technology for identification.
- Reduce dependence on manual attendance registers.
- Provide a graphical user interface for system interaction.
- Support student registration and attendance record management.
- Demonstrate the application of computer vision in a real-world system.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Face Recognition Library | Facial identification and encoding |
| Computer Vision | Image processing and facial recognition |
| CustomTkinter | Graphical user interface |
| Pandas / Excel | Attendance data management |
| Conda | Python environment management |

Note: The exact dependencies should be confirmed from the project's Python files before installation.

## Main Features

### 1. Facial Recognition

The application uses facial recognition techniques to identify individuals using registered facial images.

### 2. Student Registration

Supports the management of registered individuals whose facial information is used for identification.

### 3. Automated Attendance

Uses facial recognition to support attendance recording and reduce manual data entry.

### 4. Attendance Records

Maintains attendance information for subsequent viewing and management.

### 5. Graphical User Interface

Provides an interface for interacting with the application's functions.

### 6. Administrator Interface

Includes administrator-related functionality for managing the attendance system.

## Project Structure

```text
Face-Recognition-Attendance-System/
│
├── sum/
│   ├── ui.py
│   ├── main.py
│   ├── main1.py
│   ├── corrected.py
│   ├── corrected1.py
│   ├── user1.py
│   ├── web.py
│   └── ...
│
├── user.py
├── admin.png
├── register.png
├── start.jpg
├── exit.jpg
├── view.jpg
└── README.md
```

The repository contains the application's source code and interface assets.

Private student records and facial image datasets are excluded.

## How the System Works

1. An individual is registered in the attendance system.
2. The system uses registered facial images for identification.
3. Facial recognition algorithms process captured facial information.
4. The system compares facial information against registered records.
5. Attendance information is recorded for recognized individuals.
6. Attendance records can be accessed through the application's interface.

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/FRANKYctm/Face-Recognition-Attendance-System.git
```

### Step 2: Open the Project Directory

```bash
cd Face-Recognition-Attendance-System
```

### Step 3: Create a Python Environment

A Conda environment is recommended.

```bash
conda create -n attendance_system_env python=3.10
```

Activate the environment:

```bash
conda activate attendance_system_env
```

### Step 4: Install Dependencies

The application uses Python libraries for facial recognition,
image processing, interface development, and data management.

Install the dependencies required by the Python source files.

A verified requirements.txt file should be added to the
repository once the environment dependencies have been confirmed.

### Step 5: Run the Application

From the project directory, try:

```bash
python sum/ui.py
```

Note: This is a suggested entry point based on the project
structure. The application may require local configuration,
model files, and private registration data.

## Privacy and Security

This project demonstrates facial recognition technology for educational purposes.

To protect personal information:

- Real student attendance records are not included.
- Registered facial images are excluded.
- Private databases are not published.
- Sensitive information should not be committed to GitHub.
- Administrator authentication requires security improvements before public deployment.

## Limitations

- Facial recognition performance may vary depending on lighting and image quality.
- Recognition accuracy depends on the quality of registered images.
- The application may require local configuration before running.
- The current implementation is intended as an academic project.
- Additional authentication and security improvements are required for production use.

## Future Improvements

- Secure administrator authentication.
- Improved facial recognition accuracy.
- Database integration and optimization.
- Attendance reporting and visualization.
- Improved user interface and accessibility.
- Deployment support.
- Additional testing and documentation.

## Academic Significance

This project demonstrates practical experience in:

- Python programming
- Artificial intelligence
- Computer vision
- Facial recognition
- Application development
- User interface design
- Data management
- Software engineering

## Developer

**Collin Tebogo**

B.Sc. Information Technology  
M.Sc.

## Project Status

Academic project developed for learning and demonstration purposes.
