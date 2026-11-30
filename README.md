# Student Portal — FastAPI, Jinja2, SQLite, SQLAlchemy

A server-rendered student account application based on the supplied assignment brief. It includes registration, login, session authentication, student dashboard, admin-only access, logout, and CRUD operations for student records.

## 1. Features

### Account and authentication
- Public registration: full name, email, password (minimum 8 characters).
- Duplicate email validation; public registration always assigns `student`.
- Passwords are hashed with Argon2 using `pwdlib`; plain passwords are never stored.
- Login verifies the password hash and then stores only `user_id` in the session.
- Dashboard requires login.
- Admin route checks the database role on the backend.
- Logout clears the session.

### Student record CRUD (admin only)
- **Create:** add a student record (name, email, course, marks).
- **Read:** view all student records on the admin page.
- **Update:** edit an existing record.
- **Delete:** remove a record.
- Marks are validated from 0 to 100; student-record emails must be unique.

The `users` table stores login accounts. The separate `students` table stores academic/student records. This separation keeps authentication details distinct from the CRUD data. `students.user_id` is an optional link to a login account.

## 2. Project structure

```text
student_portal_crud/
├── main.py
├── database.py
├── models.py
├── security.py
├── create_admin.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── home.html
    ├── register.html
    ├── login.html
    ├── dashboard.html
    ├── admin.html
    ├── student_form.html
    └── error.html
```

## 3. Setup on Windows PowerShell

Open PowerShell in this project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Generate a strong local session secret and put it in `.env`. Example command:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copy the generated value after `SESSION_SECRET=` in `.env`. Keep `.env` private and never commit it.

## 4. Create an admin account

Run this trusted local setup command:

```powershell
python create_admin.py
```

Enter the admin name, email and password when prompted. The public registration form cannot create admin users.

## 5. Run the application

```powershell
uvicorn main:app --reload
```

Open http://127.0.0.1:8000

## 6. Test the application

1. Open Home → Register and create a student account.
2. Try registering with the same email again; it should be rejected.
3. Log in with the student account; the dashboard should show the account details.
4. Open `/admin` as a student; the server should return 403.
5. Log out and try `/dashboard`; you should be redirected to Login.
6. Log in with the admin account created using `create_admin.py`.
7. Open Admin Dashboard and test Create, Read, Update and Delete for student records.

## 7. Main routes

| Method | Route | Purpose | Access |
|---|---|---|---|
| GET | `/` | Home | Public |
| GET/POST | `/register` | Registration | Public |
| GET/POST | `/login` | Login | Public |
| GET | `/dashboard` | Personal dashboard | Logged-in |
| POST | `/logout` | Clear session | Logged-in |
| GET | `/admin` | List student records | Admin |
| GET/POST | `/admin/students/new` | Create student record | Admin |
| GET/POST | `/admin/students/{id}/edit` | Update student record | Admin |
| POST | `/admin/students/{id}/delete` | Delete student record | Admin |

## 8. Important security note

This is a learning project matching the assignment scope. The assignment explicitly excludes CSRF protection. Do not deploy it publicly as-is. Before production use, add CSRF protection, HTTPS, secure cookie configuration, rate limiting, robust validation, migrations, logging/monitoring, and a security review. Set `HTTPS_ONLY=true` behind HTTPS. Use a strong secret in an environment variable.
