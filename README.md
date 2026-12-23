# Student Task Tracker

A beginner-friendly Flask mini project for the Git and Docker practical.

## Features
- Add a task
- List all tasks
- Mark a task as complete
- Delete a task

## Requirements
- Python 3.10 or newer
- pip

## Run locally on Windows PowerShell

Open this folder in VS Code, then run:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Stop the server with Ctrl+C.

## Build and run with Docker

Make sure Docker Desktop is running, then run:

```powershell
docker build -t student-task-tracker:v1 .
docker run -d --name task-tracker -p 5000:5000 student-task-tracker:v1
```

Open http://localhost:5000.

To stop and remove the container:

```powershell
docker stop task-tracker
docker rm task-tracker
```

## Important note
This starter version stores tasks in memory. Tasks reset when the app restarts.
That is acceptable for the initial practical version; persistent storage can be added as an enhancement.
