
# 🌐 AJ Translator

AJ Translator is a modern Django-based web application for translating text into multiple languages, featuring a premium glassmorphic dark UI and instant, in-page translation.

---

## 🚀 Features

- 🌍 **Instant text translation**
- 🗣 **Multi-language support:**
  - Hindi (`hi`)
  - Punjabi (`pa`)
  - French (`fr`)
  - English (`en`)
- 🎨 **Premium dark UI** (glass + gradient design)
- ⚡ **Fast and lightweight**
- 🔄 **In-page translation** (no page reloads)

---

## 🛠 Tech Stack 

- Python 3.x
- Django
- [deep-translator](https://pypi.org/project/deep-translator/)
- HTML5 & CSS3

---

## 📸 Screenshot

![Screenshot](static/demo.png)

---

## ⚙️ Setup Instructions

1. **Clone the repository**
  ```bash
  git clone <your-repo-link>
  cd translator
  ```

2. **Create a virtual environment**
  ```bash
  python -m venv venv
  source venv/bin/activate   # Mac/Linux
  # For Windows:
  # venv\Scripts\activate
  ```

3. **Install dependencies**
  ```bash
  pip install django deep-translator
  ```

4. **Run the server**
  ```bash
  python manage.py runserver
  ```

5. **Open in your browser**
  [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📁 Project Structure

```
translator/
│
├── main/
│   ├── templates/
│   │   └── main/
│   │       └── index.html
│   ├── views.py
│   └── urls.py
│
├── static/
│   └── img/
│       └── screenshot.png
│
├── manage.py
└── db.sqlite3
```

---

## 💡 Future Improvements

- Live translation (AJAX, no reload)
- Copy to clipboard button
- Language swap feature
- Voice input support 🎤
- More language support

---

## 👨‍💻 Author

**AJ**  
Startup-focused developer building practical web applications.