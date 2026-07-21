# AI-Powered Student Job & Internship Matching Platform

A full-stack platform where students build detailed profiles and get personalized
job/internship recommendations, ranked by an explainable matching algorithm.

**Stack:** React (Vite) + Tailwind · FastAPI + SQLAlchemy + JWT · PostgreSQL (Neon)
**Deploy target:** Vercel (frontend) · Render (backend) · Neon (database)

This repo is being built module by module. See `PROGRESS.md` for what's done.

## Folder structure

```
student-job-platform/
├── backend/
│   ├── app/
│   │   ├── api/          # route modules (auth, students, jobs, ...) — added later
│   │   ├── core/         # config.py, database.py
│   │   ├── models/       # SQLAlchemy models — added in Module 2
│   │   ├── schemas/      # Pydantic schemas — added in Module 2+
│   │   ├── crud/         # DB access functions — added in Module 2+
│   │   ├── utils/        # helpers (security, email, etc.)
│   │   └── main.py       # FastAPI app entrypoint
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── api/          # axios instance
│   │   ├── components/   # reusable UI components — added later
│   │   ├── context/      # React context (auth, etc.) — added later
│   │   ├── pages/         # route-level pages
│   │   ├── routes/       # protected route wrappers — added later
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── .env.example
└── README.md
```

## Module 1: Project Setup — how to run it

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # then edit DATABASE_URL / SECRET_KEY
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/health` — you should see:
```json
{"status": "healthy", "environment": "development"}
```

Interactive API docs: `http://localhost:8000/docs`

> Note: `DATABASE_URL` is required to start the app, but no database tables
> exist yet — that's Module 2. For now any valid Postgres connection string
> works (it doesn't need to be reachable) since we haven't wired up a real
> query yet. If you don't have Postgres installed locally, the easiest path
> is a free Neon (https://neon.tech) database — copy its connection string
> into `.env`.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Visit `http://localhost:5173` — you should see a card that says
"Module 1: Project setup complete" with a live "Backend status" badge
that reads **ok** once the backend is running too.

## Next module

Module 2: Database Design — normalized PostgreSQL schema (Users, Students,
Companies, Jobs, Internships, Applications, Skills, StudentSkills,
Certifications, Projects, Experience, Notifications, Bookmarks) with an
ER diagram.
