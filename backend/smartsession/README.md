🚀 SmartSession – Real-Time Student Monitoring System

A real-time AI-powered student engagement and integrity monitoring platform built using Django, WebSockets, and MediaPipe.
It analyzes live webcam feed, detects confusion, cheating behavior, and provides actionable insights to teachers through a live dashboard.

Tech Stack

Python 3.10
Django + Django Channels
Daphne ASGI Server
WebSockets
MediaPipe Face Mesh
OpenCV
NumPy
React
Chart.js

Features

Live webcam capture (Student Portal)
Real-time WebSocket streaming
Personalized confusion detection using facial geometry
Gaze tracking for cheating detection
No-face / multi-face proctor alerts
Live teacher dashboard
Color-coded status (Focused, Confused, Alert)
Engagement timeline visualization

🧑‍🎓 Student Portal

Accesses webcam
Streams live frames to backend
Performs facial analysis in real-time
Sends engagement state to teacher dashboard

Teacher Dashboard

Receives live engagement data
Displays current student status
Shows session engagement timeline
Highlights integrity alerts

⚙ Project Setup
 Backend Setup

 cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
daphne smartsession.asgi:application

Frontend Setup

cd frontend
npm install
npm start

Access URLs

| Portal            | URL                                                            |
| ----------------- | -------------------------------------------------------------- |
| Student Portal    | [http://localhost:3000](http://localhost:3000)                 |
| Teacher Dashboard | [http://localhost:3000/teacher](http://localhost:3000/teacher) |


Confusion Detection Logic

SmartSession uses personalized facial geometry instead of generic emotion models.
Confusion is detected when:
Eyebrow distance decreases
Head tilt increases
Lips remain flat
relative to the student’s baseline facial structure.


| Condition                            | Action        |
| ------------------------------------ | ------------- |
| No face detected                     | Proctor Alert |
| Multiple faces detected              | Proctor Alert |
| Looking away for more than 4 seconds | Proctor Alert |
