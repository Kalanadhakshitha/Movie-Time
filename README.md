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
```
