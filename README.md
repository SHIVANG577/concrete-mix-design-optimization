# 🏗️ AI Concrete Mix Design Optimizer

An AI-powered web application that recommends an optimized concrete mix for a desired compressive strength using Machine Learning and Differential Evolution optimization.

## 🌐 Live Demo

🔗[ https://concrete-mix-design-optimization-aij6z8slkwoav2a6xkcqvx.streamlit.app/](https://concrete-mix-design-optimization-ajj6z8slkwoav2a6xkcqvx.streamlit.app/)

---

## 📌 Project Overview

Concrete mix design is an important task in civil engineering. The goal is to achieve the required compressive strength while maintaining a practical and economical mix.

This project uses a trained CatBoost Regression model to predict concrete compressive strength and Differential Evolution to automatically search for the best mix proportions for a user-defined target strength.

Instead of manually trying different combinations, the optimizer intelligently searches thousands of possible concrete mixes and recommends the most suitable one.

---

## ✨ Features

- Predict concrete compressive strength
- User selects desired target strength
- Automatic optimization of concrete mix
- Engineering constraint checking
- Water-Cement Ratio validation
- Total Mix Weight validation
- Concrete Grade estimation (M20, M25, M30...)
- Download optimized mix as CSV
- Interactive Streamlit web interface

---

## 🧠 Machine Learning Model

Model Used:

- CatBoost Regressor

Performance:

- **R² Score:** 0.95
- **MAE:** 2.40 MPa
- **RMSE:** 3.76 MPa

---

## ⚙️ Optimization Algorithm

The project uses **Differential Evolution**, a global optimization algorithm available in SciPy.

The optimizer searches for the best values of:

- Cement
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate

while keeping the concrete age fixed.

The objective function minimizes:

- Difference from target strength
- Cement usage penalty
- Water-Cement Ratio penalty
- Total Mix Weight penalty

---

## 📂 Dataset

Dataset:

**Concrete Compressive Strength Dataset**

Features:

- Cement
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate
- Age (days)

Target:

- Concrete Compressive Strength (MPa)

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- CatBoost
- Scikit-Learn
- SciPy
- Joblib

---

## 📸 Application Preview

The application allows users to:

- Select target compressive strength
- Select curing age
- Optimize concrete mix
- View engineering checks
- Download optimized mix design

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/SHIVANG577/concrete-mix-design-optimization.git
```

Move into the project folder

```bash
cd concrete-mix-design-optimization
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
concrete-mix-design-optimization
│
├── app.py
├── requirements.txt
├── README.md
├── Concrete Compressive Strength.csv
├── optimize.ipynb
├── train.ipynb
│
├── model
│   └── best_model.pkl
│
└── .gitignore
```

---

## 📈 Future Improvements

- Multi-objective optimization
- Material cost optimization
- CO₂ emission optimization
- Support for different cement grades
- Interactive optimization graphs
- PDF report generation

---

## 👨‍💻 Developer

**Shivang Kumar**

Civil Engineering Undergraduate  
Indian Institute of Technology (IIT) Ropar

---

If you found this project useful, consider giving it a ⭐ on GitHub.
