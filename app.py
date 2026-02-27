from flask import Flask, render_template, jsonify
import subprocess
import os
import signal

app = Flask(__name__)

# Global variable to track the AI process
process = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start')
def start():
    global process
    if process is None:
        # Start the virtual_mouse.py script as a separate process
        process = subprocess.Popen(["python", "virtual_mouse.py"])
        return "System Online: Tracking Started"
    return "System already running."

@app.route('/stop')
def stop():
    global process
    if process:
        # Properly kill the process
        process.terminate()
        process = None
        return "System Offline: Tracking Stopped"
    return "System is not running."

if __name__ == '__main__':
    app.run(debug=True, port=5000)