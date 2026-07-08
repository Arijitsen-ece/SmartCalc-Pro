# 🧮 SmartCalc Pro

<p align="center">

### The All-in-One Intelligent Calculator Suite

A modern multi-page calculator application built with **Python**, **Streamlit**, **NumPy**, **SymPy**, **Pandas**, and **Plotly**.

Designed with a clean modular architecture, responsive UI, persistent history, and multiple advanced mathematical utilities.

</p>

---

## 📌 Overview

**SmartCalc Pro** is a complete calculator suite that combines multiple mathematical tools into one modern web application.

Instead of switching between different calculator websites or software, users can perform everything from basic arithmetic to scientific calculations, graph plotting, matrix operations, statistics, and unit conversions—all within a single interface.

The application is built using **Streamlit's multi-page architecture**, making every module independent, maintainable, and easy to extend.

---

# ✨ Features

## ➕ Basic Calculator

- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Percentage
- Power

---

## 🔬 Scientific Calculator

Supports common scientific operations including:

- Square Root
- Factorial
- Power
- Exponential
- Natural Logarithm
- Log Base 10
- Trigonometric Functions
- Inverse Trigonometric Functions
- Degree / Radian Mode
- Mathematical Constants (π, e)

---

## 📈 Graph Plotter

Interactive graph plotting powered by Plotly.

Features include:

- Plot any mathematical function
- Zoom
- Pan
- Hover information
- Dynamic graph rendering

Example expressions:

```
sin(x)

x² + 5x + 8

exp(x)

sqrt(x)

log(x)
```

---

## 🧩 Matrix Calculator

Matrix operations include:

- Addition
- Subtraction
- Multiplication
- Transpose
- Determinant
- Inverse
- Rank

Supports matrices up to **10 × 10**.

---

## 📊 Statistics Calculator

Calculate:

- Mean
- Median
- Mode
- Variance
- Standard Deviation
- Minimum
- Maximum
- Quartiles
- Interquartile Range (IQR)

---

## 📏 Unit Converter

Supports conversion between:

- Length
- Weight
- Area
- Volume
- Time
- Speed
- Temperature

---

## 📝 History

Every calculation is automatically stored in JSON format.

Features:

- Persistent history
- Delete records
- Clear history
- Export history as CSV
- Filter previous calculations

---

## ℹ️ About

Displays:

- Project information
- Version
- Libraries used
- Developer information
- GitHub repository

---

# 🏗️ Project Architecture

```
SmartCalc-Pro
│
├── app.py
│
├── assets/
│
├── calculator/
│   ├── arithmetic.py
│   ├── scientific.py
│   ├── graph.py
│   ├── matrix.py
│   ├── statistics.py
│   ├── converter.py
│   └── history.py
│
├── pages/
│
├── utils/
│   ├── constants.py
│   ├── helpers.py
│   ├── validators.py
│   └── theme.py
│
├── data/
│
├── screenshots/
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🏛️ Software Design

The application follows a **layered modular architecture**.

### Presentation Layer

- Streamlit Pages
- User Interface
- Navigation
- Layout
- Cards
- Sidebar

↓

### Business Logic Layer

Contains all mathematical implementations.

Modules include:

- Arithmetic
- Scientific
- Matrix
- Statistics
- Graph
- Converter
- History

↓

### Utility Layer

Provides reusable functionality.

Includes:

- Validators
- Constants
- Theme
- CSS Injection
- Formatting Helpers

↓

### Storage Layer

Persistent JSON storage for:

- History
- Configuration

---

# 📂 Project Structure

```
SmartCalc-Pro/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── assets/
│
├── calculator/
│
├── pages/
│
├── utils/
│
├── data/
│
└── screenshots/
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Arijitsen-ece/SmartCalc-Pro.git
```

Go inside the project

```bash
cd SmartCalc-Pro
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

```bash
streamlit run app.py
```

The application will launch locally at

```
http://localhost:8501
```

---

# 📦 Dependencies

Main libraries used:

- Streamlit
- NumPy
- Pandas
- SymPy
- Plotly

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# 🚀 Deployment

This project can be deployed easily using **Streamlit Community Cloud**.

Deployment Steps:

1. Push project to GitHub

2. Visit

```
https://share.streamlit.io
```

3. Sign in with GitHub

4. Click **New App**

5. Select repository

6. Choose

```
app.py
```

7. Click **Deploy**

---

# 💻 Technologies Used

- Python 3
- Streamlit
- NumPy
- Pandas
- SymPy
- Plotly
- JSON
- HTML
- CSS

---

# 📋 Verification Checklist

- Clean modular architecture
- Multi-page Streamlit application
- Input validation
- Persistent JSON storage
- Responsive layout
- Custom styling
- Reusable utility functions
- Error handling
- Type hints
- Well-documented source code

---

# 🔮 Future Improvements

Possible future enhancements include:

- User Authentication
- Dark / Light Theme Toggle
- PDF Export
- Expression History Search
- Cloud Database Support
- Calculator API
- Financial Calculator
- Programmer Calculator
- Currency Converter
- Equation Solver
- Unit Testing Expansion

---

# 👨‍💻 Developer

**Arijit Sen**

Electronics & Communication Engineering (ECE)

Python Developer • Streamlit Developer • AI & Software Enthusiast

---

# 📄 License

This project is licensed under the **MIT License**.

See the **LICENSE** file for more details.

---

# ⭐ Support

If you found this project useful, consider giving the repository a ⭐ on GitHub.

It helps support future development and encourages continued improvements.