# 🚀 SmartSession – Real-Time Student Monitoring System

**SmartSession** is a real-time, AI-powered **student engagement + integrity monitoring platform** built using **Django, WebSockets, and MediaPipe**.

It analyzes live webcam feed, detects:
✅ confusion / low engagement  
✅ cheating behaviour (gaze tracking)  
✅ no-face / multi-face proctoring alerts  

and provides **actionable insights to teachers** through a live dashboard.

---

## 📌 Key Highlights

- 🎥 Live webcam monitoring (student side)
- ⚡ Real-time communication using WebSockets
- 🧠 Personalized confusion detection (facial geometry baseline)
- 👀 Cheating detection using gaze tracking
- 🚨 Proctor alerts (no face / multiple faces)
- 📊 Live teacher dashboard with timeline + analytics

---

## 🛠️ Tech Stack

### Backend
- Python 3.10  
- Django  
- Django Channels  
- Daphne (ASGI Server)  
- WebSockets  

### AI / Computer Vision
- MediaPipe Face Mesh  
- OpenCV  
- NumPy  

### Frontend
- HTML/CSS
- Chart.js  

---

## ✨ Features

✅ **Student Portal**
- Live webcam capture
- Real-time frame streaming to backend
- Facial landmark analysis using MediaPipe
- Engagement state detection (Focused / Confused / Alert)

✅ **Teacher Dashboard**
- Live monitoring of student engagement
- Color-coded student status display
- Engagement timeline visualization
- Integrity alert highlighting (proctor alerts)

---

## 🧑‍🎓 Student Portal Workflow

1. Student opens portal
2. Webcam access is enabled
3. Frames are streamed to backend via WebSockets
4. System analyzes face landmarks
5. Engagement state + alerts are sent to teacher dashboard

---

## 👩‍🏫 Teacher Dashboard Workflow

1. Dashboard connects to WebSocket server
2. Receives live engagement + alerts in real time
3. Displays:
   - Current student status
   - Timeline graph
   - Proctoring alerts

---

## 🎥 Demo Video

👉 [Click here to watch demo video](https://drive.google.com/file/d/1m4SXylDn3ZcQO_ueJGs0g0JnIrqvBmx0/view?usp=sharing)

---

## ⚙️ Project Setup

### ✅ Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
daphne smartsession.asgi:application
```
### ✅ Frontend Setup
```bash
cd frontend
npm install
npm start
```
🌐 Access URLs
```bash
| Portal            | URL                                                            |
| ----------------- | -------------------------------------------------------------- |
| Student Portal    | [http://localhost:3000](http://localhost:3000)                 |
| Teacher Dashboard | [http://localhost:3000/teacher](http://localhost:3000/teacher) |
```

🧠 Confusion Detection Logic
```bash
SmartSession uses personalized facial geometry instead of generic emotion models.
Confusion is detected when:
Eyebrow distance decreases
Head tilt increases
Lips remain flat
```

🚨 Proctoring / Integrity Alerts
```bash
| Condition                            | Action        |
| ------------------------------------ | ------------- |
| No face detected                     | Proctor Alert |
| Multiple faces detected              | Proctor Alert |
| Looking away for more than 4 seconds | Proctor Alert |
```

📈 Status Labels (Teacher Dashboard)
```bash
🟢 Focused
🟡 Confused
🔴 Alert
```
👩‍💻 Author
```bash
Priya Gupta
📌 GitHub: PriyaGupta2024
```
