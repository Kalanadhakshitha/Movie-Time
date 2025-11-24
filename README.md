# 🎬 Movie Time

**Movie Time** is a modern, responsive movie discovery web application inspired by streaming platforms like Netflix. It allows users to browse trending movies and TV shows, manage a personal watchlist, rate content, and search for their favorites.

Built with a **React** frontend and a **Flask** backend, this project features secure JWT authentication and a glassmorphism-styled dark UI.

## 🚀 Features

- **🔐 User Authentication:** Secure Login and Registration using JWT & Bcrypt.
- **🎥 Content Discovery:** Browse "Trending Now", "Top Picks", Movies, and TV Shows.
- **📝 Watchlist Management:** Add or remove movies/shows to your personal list.
- **⭐ Rating System:** Rate movies on a scale of 1 to 5 stars.
- **🔍 Smart Search:** Search functionality for movies and categories.
- **🎨 Modern UI:** Fully responsive Dark Mode design with glassmorphism effects and background blur.
- **👤 User Profile:** Manage user details and view watchlist stats.

---

## 🛠️ Tech Stack

### **Frontend**

- **React.js** (Vite)
- **CSS3** (Custom Styling, Flexbox, Grid, Glassmorphism)
- **React Router** (Navigation)

### **Backend**

- **Python** (Flask Framework)
- **SQLite** (Database)
- **SQLAlchemy** (ORM)
- **Flask-JWT-Extended** (Authentication)
- **Flask-CORS** (Cross-Origin Resource Sharing)

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### Prerequisites

- Node.js & npm installed
- Python 3.x installed

### 1️⃣ Backend Setup

Navigate to the backend folder:

```bash
cd backend

Create a virtual environment:
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

Install dependencies:

Bash
pip install -r requirements.txt

Seed the database (Initial data):

Bash
python seed.py


Run the server:

Bash
python app.py

Backend will run on: http://localhost:5000

2️⃣ Frontend Setup

Open a new terminal and navigate to the frontend folder:

Bash
cd frontend

Install dependencies:
Bash
npm install

Run the application:

Bash
npm run dev

Frontend will run on: http://localhost:5173

📸 Screenshots
<img width="1920" height="1080" alt="MovieT3" src="https://github.com/user-attachments/assets/d250cd79-45d0-4e7d-8205-47f869eb3ef1" />
<img width="1920" height="1080" alt="MovieT2" src="https://github.com/user-attachments/assets/d29eec6f-cbe9-4be7-9214-9bce447d788d" />
<img width="1920" height="1080" alt="MovieT1" src="https://github.com/user-attachments/assets/b35e2290-75f1-4b3e-9d51-0b95bc0c5eda" />
<img width="1920" height="1080" alt="MovieT4" src="https://github.com/user-attachments/assets/3d511894-742a-40e7-bcb8-935b25d2d0ea" />

