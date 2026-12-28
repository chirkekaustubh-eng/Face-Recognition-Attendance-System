# Face Recognition Attendance System

A desktop **Face Recognition Attendance System** built with Python, Tkinter, OpenCV (`LBPHFaceRecognizer`), Pillow, and MySQL.

## Features

- **Student Management (`student.py`)**: Add, update, delete, search students in MySQL, and capture 100 grayscale face samples via webcam (`Take Pic`).
- **Dataset Training (`train.py`)**: Train an OpenCV LBPH face recognizer on captured student face samples and save `clf.xml`.
- **Live Face Recognition (`face_recognition.py`)**: Detect and recognize faces from the webcam in real time and record attendance to `attendance.csv`.
- **Attendance Panel (`attendance.py`)**: Import/export `attendance.csv` and manage attendance records in MySQL (`stdattendance`).
- **Login & Registration (`login.py`, `register.py`)**: Optional teacher/admin authentication with password recovery.

## Prerequisites

- Python 3.10+ (with Tkinter)
- MySQL Server running on `localhost:3306`
- A working webcam for capturing face samples and live recognition

## Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   > Note: `opencv-contrib-python` is required for `cv2.face.LBPHFaceRecognizer_create()`. Do not install `opencv-python` alongside it.

2. **Configure MySQL credentials (optional):**
   By default, `app_config.py` connects using:
   - `DB_HOST=localhost`
   - `DB_PORT=3306`
   - `DB_USER=root`
   - `DB_PASSWORD=root`
   - `DB_NAME=face_recognition`

   Override any of these via environment variables before running.

3. **Initialize the MySQL database and tables:**
   ```bash
   python setup_db.py
   ```
   This creates the `face_recognition` database and the `student`, `stdattendance`, and `regteach` tables.

## Usage

Run the main dashboard directly:
```bash
python main.py
```

Or start from the login screen (`admin` / `admin` or a registered user):
```bash
python login.py
```

### Workflow
1. Open **Student Panel**, enter student details, click **Save**, then click **Take Pic** to capture face samples.
2. Click **Data Train** to train the LBPH classifier (`clf.xml`).
3. Click **Face Detector** to recognize faces and log attendance to `attendance.csv` (press `Esc`, `Q`, `Enter`, or close the window to exit).
4. Open **Attendance** to import/export CSV records and sync/edit MySQL attendance records.
