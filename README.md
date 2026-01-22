# 🧠 Smart Queue Management System

An AI-assisted smart queue management system built using **FastAPI**, **Streamlit**, and **SQLite** to manage real-time queues and predict customer wait times.
This project follows a clean backend architecture with separated routes, services, and models.


---

## 🚀 Features

- Join and serve customers using FIFO queue logic
- Real-time queue status via REST APIs
- AI-based wait time prediction
- Admin dashboard built with Streamlit
- Database-backed queue persistence

---

## 🛠️ Tech Stack

- **Backend:** FastAPI, SQLAlchemy
- **Frontend:** Streamlit (Admin Dashboard)
- **Database:** SQLite
- **Language:** Python
- **API Docs:** Swagger UI

---

## 📂 Project Structure

backend/
└─ app/
├─ routes/
├─ models/
├─ services/
├─ database.py
└─ main.py

streamlit_admin/
└─ app.py


---

## ▶️ How to Run

### Backend
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload

cd streamlit_admin
streamlit run app.py
