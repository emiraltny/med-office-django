# 🏥 Doctor's Office Management System

A web-based **Doctor's Office Management System** built with **Django** featuring role-based access control (RBAC) designed for doctors and medical secretaries. The system handles patient examination records, appointment scheduling with time-slot blocking, medicine library management, and secretary account management.

---

## 🚀 Features

### 👨‍⚕️ Doctor Role
* **Secretary Management:** Create, view, edit, and delete secretary accounts.
* **Calendar Blocking:** Block specific date and time ranges when unavailable (secretaries cannot schedule appointments during blocked time slots).
* **Patient & Examination Records:** View patient examination history, create new records, and delete records.
* **Medicine Management:** Full CRUD operations (Create, Read, Update, Delete) for prescribed medicines and dosage information.

### 👩‍💼 Secretary Role
* **Appointment Management:** Schedule new patient appointments, list upcoming appointments, and cancel existing appointments.
* **Conflict Prevention:** Automatic verification against doctor calendar blocks to prevent double-booking or scheduling during unavailable slots.
* **Patient Registration:** Create patient examination entries.

---

## 🔑 Test Accounts (Mail – Password)

Pre-configured credentials available for testing the application:

| Role | Mail | Password |
|---|---|---|
| 👨‍⚕️ **Doctor** | `emiraltunay256@gmail.com` | `emir7025` |
| 👩‍💼 **Secretary** | `secretary@example.com` | `emir7025` |

---

## 🛠️ Tech Stack & Requirements

* **Backend Framework:** Python 3.10+, Django 5.1.4
* **Database:** SQLite3
* **Dependency & Environment Management:** `Pipenv` (`Pipfile` & `Pipfile.lock`)
* **Email Service:** Custom SMTP Backend Integration

---

## 💻 Installation & Quick Start

### 1. Clone the Repository
```bash
git clone <repo-url>
cd med-office-django
```

### 2. Install Dependencies & Activate Virtual Environment
Using **Pipenv**:
```bash
# Install dependencies from Pipfile.lock
pipenv install

# Activate the virtual environment
pipenv shell
```

*(Alternatively, using standard `pip`: `pip install django`)*

### 3. Run Database Migrations
```bash
python manage.py migrate
```

### 4. Start the Development Server
```bash
python manage.py runserver
```

Open your browser and navigate to: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📁 Project Structure

```text
med-office-django/
├── accounts/            # CustomUser model, email auth, role decorators, secretary management
├── appointments/        # Appointment scheduling, list views, calendar block management
├── medicines/           # Medicine database CRUD operations
├── patients/            # Patient examination records management
├── office_management/   # Core Django project settings & main routing
├── db.sqlite3           # SQLite database
├── manage.py            # Django CLI utility
├── Pipfile              # Pipenv package manifest
├── Pipfile.lock         # Locked dependency versions
└── LICENSE              # MIT License file
```

---

## 📜 License

This project is licensed under the [MIT License](file:///c:/Users/Emir/Desktop/doctors_office/med-office-django/LICENSE) - see the LICENSE file for details.
