# AI Attendance System

A complete web-based face recognition attendance system with Flask backend and modern frontend.

## Project Structure

```
face-attendance/
├── attendance-project.py          # Original face recognition script (UNCHANGED)
├── Attendance.csv                 # Attendance data file
├── app.py                        # Flask backend server
├── requirements.txt              # Python dependencies
├── templates/
│   └── index.html               # Flask template version
├── static/
│   └── style.css                # CSS styles for Flask version
└── project-frontend/            # Standalone frontend folder
    ├── index.html               # Frontend HTML (connects to backend API)
    └── style.css                # Frontend CSS styles
```

## Setup Instructions

### 1. Activate Virtual Environment

```bash
# If venv doesn't exist, create it:
python -m venv venv

# Activate virtual environment:
.\venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the System

**Option A: Using Flask Integrated Frontend**
```bash
python app.py
```
Then open: http://localhost:5000

**Option B: Using Separate Frontend**
1. Start the backend:
```bash
python app.py
```

2. Open the frontend file in your browser:
```
project-frontend/index.html
```

## Features

- **Web Interface**: Modern, responsive UI with real-time updates
- **Process Management**: Start/stop attendance process safely
- **Live Updates**: Attendance table refreshes every 2 seconds
- **Status Indicators**: Visual feedback for system status
- **Error Handling**: Comprehensive error management
- **Cross-platform**: Works on Windows, Mac, and Linux

## API Endpoints

- `GET /` - Main page (Flask version)
- `GET /attendance` - Get attendance data as JSON
- `POST /start` - Start attendance process
- `POST /stop` - Stop attendance process
- `GET /status` - Check current status

## Important Notes

- **attendance-project.py is NEVER modified** - runs as separate process
- Only one instance can run at a time
- CSV file is read safely without conflicts
- Backend handles process termination gracefully
- Frontend updates automatically without page refresh

## Troubleshooting

1. **Camera not working**: Ensure your webcam is connected and not used by other apps
2. **Port 5000 in use**: Change port in app.py (`app.run(port=5001)`)
3. **Dependencies missing**: Run `pip install -r requirements.txt` in activated venv
4. **Face recognition not working**: Ensure ImagesAttendance folder exists with student images

## Usage

1. Click "Start Attendance" to begin face recognition
2. System will detect faces and log attendance automatically
3. Click "End Attendance" to stop the process
4. Table updates in real-time showing all attendance records
