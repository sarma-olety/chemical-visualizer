Project structure
chemical-visualizer/
│
├── backend/          # Django REST API
├── web-frontend/     # React + Chart.js frontend
├── desktop-app/      # PyQt5 + Matplotlib desktop app
├── sample_equipment_data.csv
└── README.md

Features:
CSV upload (Web & Desktop)
Data summary API (count, averages, type distribution)
Web visualization using Chart.js
Desktop visualization using Matplotlib
Stores last 5 uploaded dataset summaries
Generates downloadable PDF report
Token-based authentication
Sample CSV provided for demo/testing

Tech Stack:
Backend: Django, Django REST Framework
Frontend: React, Axios, Chart.js
Desktop App: PyQt5, Matplotlib
Database: SQLite
Version Control: Git, GitHub

Clone repository:
git clone https://github.com/<your-username>/chemical-visualizer.git
cd chemical-visualizer

Backend Setup:
cd backend
python -m venv venv
venv\Scripts\activate

Install dependencies:
pip install django djangorestframework django-cors-headers pandas reportlab
python manage.py migrate
python manage.py createsuperuser
python manage.py drf_create_token <username>
python manage.py runserver
http://127.0.0.1:8000/

Web Frontend Setup:
cd ../web-frontend
npm install
npm start
http://localhost:3000/


Desktop app setup:
cd ../desktop-app
pip install pyqt5 requests matplotlib
TOKEN = "<YOUR_AUTH_TOKEN>"
python main.py

Sample Csv:
using sample csv you can verify its testing

pdf report :
http://127.0.0.1:8000/api/report/
