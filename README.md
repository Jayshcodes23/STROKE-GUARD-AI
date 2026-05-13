# StrokeGuard AI - Stroke Prediction Web Application

A machine learning-powered web application built with Django that assesses user health parameters to predict the likelihood of a stroke.

---

## 🚀 Features

- **Intuitive User Interface**: Clean, responsive frontend pages (`home`, `predict`, `result`) for seamless data input.
- **Machine Learning Integration**: Utilizes pre-trained models stored in `savedModels/` to instantly evaluate stroke risk based on clinical parameters.
- **Secure & Local**: Runs entirely locally or can be deployed easily to cloud platforms.

---

## 🛠️ Technology Stack

- **Backend**: Python, Django
- **Frontend**: HTML5, Vanilla CSS
- **Machine Learning**: Scikit-Learn, Pandas, NumPy

---

## 📦 Project Structure

```text
Stroke/
│
├── Predict/               # Django app containing ML inference logic and views
├── savedModels/           # Directory storing serialized pre-trained ML models
├── Templates/             # HTML templates (home.html, predict.html, result.html)
├── Stroke/                # Main Django project configuration folder
├── manage.py              # Django command-line utility
└── README.md              # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/your-repo-name.git
cd Stroke
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
Ensure you have the required Python packages installed:
```bash
pip install django scikit-learn pandas numpy
```

### 4. Run Database Migrations
```bash
python manage.py migrate
```

### 5. Start the Development Server
```bash
python manage.py runserver
```

Open your web browser and navigate to: **`http://127.0.0.1:8000/`**

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
