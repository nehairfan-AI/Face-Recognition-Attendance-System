# Face Recognition Attendance System

An AI-based attendance management system developed using Python, OpenCV, MySQL, and Tkinter.

## Project Overview

The Face Recognition Attendance System automates student attendance using face recognition technology. It provides a graphical interface for student registration, face data collection, model training, face recognition, and attendance management.

## Features

- Student Registration
- Face Data Collection
- Face Recognition
- Model Training
- Automatic Attendance Management
- Attendance Records
- Analytics Dashboard
- MySQL Database Integration

## Technologies Used

- Python
- OpenCV
- MySQL
- Tkinter
- NumPy
- Pillow

## Screenshots

### Main Dashboard
![Main Dashboard](screenshots/dashboard.png)

### Student Registration
![Student Registration](screenshots/student.png)

### Face Recognition
![Face Recognition](screenshots/recognition.png)

### Attendance Records
![Attendance Records](screenshots/attendance.png)

### Analytics Dashboard
![Analytics Dashboard](screenshots/analytics.png)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/nehairfan-AI/Face-Recognition-Attendance-System.git
```

2. Open the project folder:

```bash
cd Face-Recognition-Attendance-System
```

3. Create a virtual environment:

```bash
python -m venv face_env
```

4. Activate the virtual environment on Windows:

```bash
face_env\Scripts\activate
```

5. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Database Configuration

1. Install and configure MySQL Server.
2. Create a database named `face_attendance`.
3. Set database credentials using environment variables.

**Windows PowerShell:**

```powershell
$env:DB_USER="your_mysql_username"
$env:DB_PASSWORD="your_mysql_password"
```

4. Make sure MySQL Server is running.
5. Ensure the required database tables are created before running the application.

## How to Run

Run the main application:

```bash
python main.py
```

## Developer

**Neha Irfan**

BS Artificial Intelligence

The University of Faisalabad

## License

This project is shared for educational and learning purposes. Please contact the author for permission before redistributing or using it commercially.