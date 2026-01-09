# 🚀 ML Spam Classifier with Docker & CI/CD

This project is a **Machine Learning based Spam Classification API**  
built using **Python, Flask, Scikit-Learn, Docker & GitHub Actions**.

---

## 📌 Features

✔ Real dataset (Kaggle)  
✔ Train-Test split  
✔ Model evaluation  
✔ REST API  
✔ Dockerized application  
✔ CI/CD pipeline (GitHub Actions)  
✔ Production-ready project structure  

---

## 🗂 Project Structure

```
ML-CI-CD-With-Docker/
│
├── app.py
├── train_model.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
├── .gitignore
│
├── data/
│   └── spam.csv
│
├── models/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── tests/
│   └── test_api.py
│
└── logs/
    └── app.log
```

---

## ⚙ Tech Stack

- Python 3.11  
- Flask  
- Scikit-learn  
- Pandas  
- Docker  
- GitHub Actions  

---

## 🧠 Model Training

Train the model using:

```bash
python train_model.py
```

### This script:
- Loads dataset  
- Vectorizes text  
- Trains Naive Bayes model  
- Evaluates accuracy  
- Saves model & vectorizer  

---

## 🌐 Run API Locally

```bash
python app.py
```

Open in browser:

```
http://localhost:5000
```

---

## 🔥 API Endpoint

### POST `/predict`

**Request**
```json
{
  "msg": "Win free iphone now"
}
```

**Response**
```json
{
  "prediction": "spam"
}
```

---

## 🐳 Run with Docker

Build & run container:

```bash
docker-compose up --build
```

Access:

```
http://localhost:5000
```

---

## ⚡ CI/CD Pipeline

GitHub Actions automatically:

✔ Runs on every push  
✔ Installs dependencies  
✔ Trains model  
✔ Runs test script  

Workflow file:

```
.github/workflows/ci.yml
```

---

## 📊 Model Performance

| Class | Precision | Recall | F1-score |
|--------|-----------|--------|----------|
| ham | 0.98 | 1.00 | 0.99 |
| spam | 0.99 | 0.89 | 0.94 |

---

## 🧪 API Testing

Run test script:

```bash
python tests/test_api.py
```

---

## 👨‍💻 Author

**Damodar Sadavarte**  
Software Developer | Data Analyst | AI & ML Engineer  

📧 Email: **damodarsadavarte2000@gmail.com**

---

## ⭐ Support

If you like this project  
Give a ⭐ on GitHub

---

## 📄 License

This project is for learning purpose.  
Free to use.
