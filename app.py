from flask import Flask, render_template, jsonify, request
import subprocess
import os
import csv
import threading
import time
from datetime import datetime

app = Flask(__name__)

# Global variable to store the attendance process
attendance_process = None
process_lock = threading.Lock()

def stop_existing_attendance_processes():
    """Stop any existing attendance processes that might be running"""
    try:
        import psutil
        current_pid = os.getpid()
        
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                cmdline = ' '.join(proc.info['cmdline'] or [])
                if 'attendance-project.py' in cmdline and proc.info['pid'] != current_pid:
                    print(f"Stopping existing attendance process: {proc.info['pid']}")
                    proc.terminate()
                    proc.wait(timeout=3)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
    except ImportError:
        print("psutil not available - cannot check for existing processes")
    except Exception as e:
        print(f"Error stopping existing processes: {e}")

def read_attendance_csv():
    """Read attendance data from CSV file and return as list of dictionaries"""
    try:
        attendance_data = []
        csv_path = 'Attendance.csv'
        
        if not os.path.exists(csv_path):
            return []
        
        with open(csv_path, 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Only add row if it has valid data (skip empty rows)
                if row.get('Name') and row.get('Name').strip() and row.get('Time') and row.get('Time').strip():
                    attendance_data.append({
                        'Name': row.get('Name', '').strip(),
                        'Time': row.get('Time', '').strip()
                    })
        
        return attendance_data
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return []

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/attendance', methods=['GET'])
def get_attendance():
    """API endpoint to get attendance data as JSON"""
    try:
        data = read_attendance_csv()
        return jsonify({
            'status': 'success',
            'data': data,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/start', methods=['POST'])
def start_attendance():
    """Start the attendance process"""
    global attendance_process
    
    with process_lock:
        if attendance_process and attendance_process.poll() is None:
            return jsonify({
                'status': 'error',
                'message': 'Attendance is already running'
            }), 400
        
        try:
            # Start attendance-project.py as a background process
            attendance_process = subprocess.Popen(
                ['python', 'attendance-project.py'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=os.getcwd()
            )
            
            return jsonify({
                'status': 'success',
                'message': 'Attendance started successfully',
                'process_id': attendance_process.pid
            })
            
        except Exception as e:
            return jsonify({
                'status': 'error',
                'message': f'Failed to start attendance: {str(e)}'
            }), 500

@app.route('/stop', methods=['POST'])
def stop_attendance():
    """Stop the attendance process"""
    global attendance_process
    
    with process_lock:
        if not attendance_process or attendance_process.poll() is not None:
            return jsonify({
                'status': 'error',
                'message': 'No attendance process is running'
            }), 400
        
        try:
            # Terminate the process
            attendance_process.terminate()
            
            # Wait for process to terminate
            try:
                attendance_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                # Force kill if it doesn't terminate gracefully
                attendance_process.kill()
                attendance_process.wait()
            
            attendance_process = None
            
            return jsonify({
                'status': 'success',
                'message': 'Attendance stopped successfully'
            })
            
        except Exception as e:
            return jsonify({
                'status': 'error',
                'message': f'Failed to stop attendance: {str(e)}'
            }), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Get the current status of the attendance process"""
    global attendance_process
    
    with process_lock:
        if attendance_process and attendance_process.poll() is None:
            return jsonify({
                'status': 'running',
                'process_id': attendance_process.pid
            })
        else:
            return jsonify({
                'status': 'stopped'
            })

if __name__ == '__main__':
    # Stop any existing attendance processes first
    stop_existing_attendance_processes()
    
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    # Create static directory if it doesn't exist
    if not os.path.exists('static'):
        os.makedirs('static')
    
    print("Starting AI Attendance System...")
    print("Open http://localhost:5000 in your browser")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
