# Morph Academy Backend

FastAPI backend for managing leads, students, attendance, fees, dashboard analytics, staff authentication, and the course chatbot.

## Features

- Leads: create, list, filter by status, update follow-up details, and delete.
- Students: create, filter by course/status, update, and delete.
- Attendance: mark, list, view one student's history, update, and delete.
- Fee management: set total fee, discount, and due date; record dated payments; view paid/pending/overdue status and full payment history.
- Dashboard: chart-ready lead-status, student-course, seven-day attendance, and fee summaries.
- Access: valid login is required for management endpoints. Fee plan/payment changes, attendance update/delete, dashboard, and staff creation require an `admin` role.
- Student portal: admin creates a student's login credentials; that student can log in and view only their own profile, fees, payment history, and attendance.

## Setup

Use one project folder only. The backend in this workspace is:

```powershell
cd "E:\morpha App\backend\backend"
```

Create and activate a virtual environment, then install dependencies:

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and enter real values. Never commit or share the contents of `.env`.

Run the fee schema upgrade once on an existing database:

```powershell
python database\migrate_fee_schema.py
```

Start the API:

```powershell
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to test every API from Swagger UI.

## Admin setup

The first account must use `role: "admin"`. After that, only a logged-in admin can create further staff accounts.

1. `POST /auth/signup` with the first admin's name, email, password, and role.
2. `POST /auth/login` to receive an access token.
3. In Swagger UI click **Authorize** and enter `Bearer <access_token>`.

## Dashboard data for graphs

`GET /dashboard/overview` returns data ready for frontend charts:

- `lead_status_chart`: lead count by status.
- `student_course_chart`: enrolled student count by course.
- `attendance_last_7_days`: daily present/absent/leave counts.
- `totals`: total leads/students, total fees, discount, paid, pending, and overdue count.
- `recent_leads`: latest five enquiries.

The frontend can display these using Chart.js, Recharts, or any graph library.

## Fee workflow

1. Create a student with `fees_total`, optional `discount_amount`, and optional `fee_due_date`.
2. Admin can correct these values with `PUT /fees/student/{student_id}/plan`.
3. Admin records each payment through `POST /fees/payments`; each record stores amount, date, payment mode, notes, and receiver.
4. `GET /fees/student/{student_id}` shows total fee, discount, payable amount, paid amount, pending amount, due date, payment history, and status (`paid`, `pending`, or `overdue`).
5. `GET /fees/pending` lists every student with outstanding fees. `PUT` and `DELETE /fees/payments/{payment_id}` allow an admin to correct a payment.

## Student login and self-service portal

After creating a student, an admin sets the student's login ID and password with `POST /students/{student_id}/credentials`. If `login_id` is omitted, the API generates one such as `STU-00015`.

The student then logs in with `POST /student-auth/login`. Use the returned bearer token only with:

- `GET /student-portal/me`
- `GET /student-portal/me/fees`
- `GET /student-portal/me/attendance`

Student tokens cannot call staff, attendance-management, fee-management, lead, dashboard, or other students' endpoints.

## Important endpoints

| Purpose | Endpoint |
| --- | --- |
| API health | `GET /` and `GET /test-db` |
| Login | `POST /auth/login` |
| Leads | `/leads/` |
| Students | `/students/` |
| Attendance | `/attendance/` |
| Fees | `/fees/` |
| Dashboard | `GET /dashboard/overview` |
| Chatbot | `POST /chat/` |

The current Groq key must be valid for the chatbot to return live replies. If it is invalid, `/chat/` safely returns HTTP 503.
