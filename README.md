# SmartFormValidator

SmartFormValidator is a Django-based web application designed to demonstrate robust form validation using both frontend and backend techniques.

---

## 🚀 Features

* ✅ Client-side validation using JavaScript
* ✅ Server-side validation using Django
* ✅ Clean and structured project architecture
* ✅ Static file management (CSS & JS)
* ✅ Easy to extend for real-world applications

---

## 🛠️ Tech Stack

* Backend: Django (Python)
* Frontend: HTML, CSS, JavaScript
* Database: SQLite (default Django DB)

---

## 📁 Project Structure

```
SmartFormValidator/
│
├── SmartFormValidator/      # Main Django project settings
├── formapp/                 # Application module
├── static/                  # Static files (CSS, JS)
├── templates/               # HTML templates
├── manage.py
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/muhammadshamilv/SmartFormValidator.git
cd SmartFormValidator
```

### 2. Create virtual environment

```bash
python3 -m venv env
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Start development server

```bash
python manage.py runserver
```

### 6. Open in browser

```
http://127.0.0.1:8000/
```

---

## 📌 Usage

* Fill out the form on the homepage
* Frontend validation will trigger instantly
* Backend validation ensures secure data handling

---

## 🔒 Notes

* Do not upload virtual environment (`env/`)
* Do not include database file (`db.sqlite3`) in production
* Use `.env` for sensitive configurations

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

