# Module 12 Authentication Project

A React and TypeScript front end with a Flask API that handles login, protected pages, and role based content.

## What it has
- Login form connected to a Flask API
- AuthContext that keeps you logged in after a refresh
- ProtectedRoute that redirects to /login
- RoleGuard for student and admin content
- Logout

## Test logins
- student / password
- admin / password

## How to run
Backend:
```
cd backend
pip install -r requirements.txt
python app.py
```
Frontend:
```
cd frontend
npm install
npm run dev
```
The frontend uses `VITE_API_URL` in `frontend/.env` for the API address.
