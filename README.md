👥 Team Availability Tracker

📌 Project Description

The Team Availability Tracker is a web-based application that displays a list of team members and their current availability status.

Users can change their availability using ON/OFF toggle switches. Whenever a toggle is changed, the updated availability is saved in an SQLite database and reflected on the dashboard.

🚀 Features

- Display a list of team members.
- Show Available and Busy status.
- ON/OFF availability toggle switches.
- Automatically update availability in the database.
- Display total available and busy members.
- Maintain availability status after refreshing the page.
- Responsive and user-friendly dashboard.

🛠️ Technologies Used

- HTML
- CSS
- JavaScript
- Python
- Flask
- SQLite

📂 Project Structure

Team-Availability-Tracker/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder

cd team-availability-tracker

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python app.py

5. Open in browser

http://127.0.0.1:5000

💾 Database

SQLite is used to store team member details and their availability status.

The database is automatically created when the application starts.

🎯 Project Objective

To understand conditional rendering, frontend and backend communication, database connectivity, Boolean values, and state synchronization using Python Flask and JavaScript.

👨‍💻 Author

Developed as part of an internship task.
