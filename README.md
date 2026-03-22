# 🚀 Customer Churn Prediction (End-to-End Machine Learning Project)

## 📌 Problem Statement

Customer churn is a major challenge for subscription-based businesses. Predicting which customers are likely to leave enables companies to take proactive retention measures.

This project builds a **complete machine learning pipeline** to:

* Predict customer churn
* Identify key churn drivers
* Provide actionable business insights

---

## 🧠 Project Overview

This project follows a structured ML workflow:

1. Data Preprocessing
2. Feature Engineering
3. Model Training
4. Model Evaluation
5. Business Insights

---

## 🛠️ Tech Stack

| Category         | Tools Used            |
| ---------------- | --------------------- |
| Programming      | Python                |
| Data Processing  | Pandas, NumPy         |
| Machine Learning | Scikit-learn, XGBoost |
| Visualization    | Matplotlib, Seaborn   |
| Deployment       | Streamlit             |
| Notebook         | Jupyter               |

---

## ⚙️ Features Implemented

✔ Handling categorical data (Label + One-Hot Encoding)
✔ Feature scaling (StandardScaler, MinMaxScaler)
✔ Outlier detection (IQR, Z-score)
✔ Feature engineering (CLV, tenure groups, etc.)
✔ Multiple ML models (Logistic Regression, Random Forest, XGBoost)
✔ Hyperparameter tuning (GridSearchCV)
✔ Model evaluation (Accuracy, Precision, Recall, F1, ROC-AUC)

---

## 📂 Project Structure

```
customer-churn-ml/
│
├── data/
├── notebooks/
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   ├── evaluation.py
│
├── models/
├── outputs/
├── app/
├── README.md
├── requirements.txt
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/customer-churn-ml.git
cd customer-churn-ml
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Jupyter Notebook

```bash
jupyter notebook notebooks/churn.ipynb
```

### 4️⃣ Run Streamlit App (Optional)

```bash
streamlit run app/app.py
```

---

## 📊 Model Performance

| Model               | Accuracy | ROC-AUC |
| ------------------- | -------- | ------- |
| Logistic Regression | 78%      | 0.82    |
| Random Forest       | 85%      | 0.90    |
| XGBoost             | 88%      | 0.93    |

---

## 📈 Key Insights

* Customers with **monthly contracts** churn more
* **Higher monthly charges** increase churn probability
* **Longer tenure** reduces churn risk

---

## 💼 Business Impact

* 🎯 Improves customer retention strategies
* 📉 Reduces churn rate
* 📈 Increases revenue through targeted actions

---

## 🔮 Future Improvements

* Add real-time prediction API
* Deploy model on cloud (AWS/GCP)
* Use advanced models (LightGBM)

---

## 👨‍💻 Author

Alan Paul
Machine Learning Enthusiast
