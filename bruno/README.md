# Portfolio Website

A portfolio website showcasing my skills, education background, and work experience.

## Technology Stack

- Frontend: React, TypeScript, and Vite
- Backend: Python, Django, and Django REST Framework
- Database: SQLite by default

## Prerequisites

- Node.js 18 or newer
- Python 3.12 or newer

## Frontend Setup

From the repository root, run:

```powershell
cd bruno
npm install
npm run dev
```

The frontend is available at `http://localhost:5173`.

To configure a custom backend URL, create `bruno/.env` and add:

```dotenv
VITE_API_URL=http://127.0.0.1:8000
```

## Backend Setup

From the repository root, run:

```powershell
cd joshua
python -m venv ..\virtual
..\virtual\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000`.

## Running the Project

Start the backend and frontend in separate terminals:

```powershell
# Terminal 1
cd joshua
..\virtual\Scripts\Activate.ps1
python manage.py runserver
```

```powershell
# Terminal 2
cd bruno
npm run dev
```
