# Hello World AI App

A beginner-friendly Machine Learning web application built using Python, Streamlit, NumPy, and Scikit-learn. This project demonstrates how a Linear Regression model can generate predictions from interactive user input.

## Overview

The application trains a simple Linear Regression model using sample data and provides an interactive slider through which users can enter an input value and view the predicted output.

The model learns the relationship:

\[
y = 2x + 3
\]

## Features

- Interactive web interface built with Streamlit.
- Linear Regression model using Scikit-learn.
- User input through a slider.
- Real-time prediction display.
- Separate files for application logic and model training.

## Technologies Used

- Python
- Streamlit
- NumPy
- Scikit-learn

## Project Structure

```text
Hello_World_AI_APP/
│
├── app.py
├── model.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── screenshots/
│   └── app.png
└── tests/
    └── test_model.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Rohithganesan192/Hello_World_AI_APP.git
cd Hello_World_AI_APP
```

### 2. Create and activate a virtual environment

```bash
python -m venv env1
```

Windows Command Prompt:

```cmd
env1\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will open in your default browser.

## Model Details

The project uses Scikit-learn's `LinearRegression` model.

The model is trained using the following sample data:

| Input (x) | Output (y) |
| --------: | ---------: |
|         1 |          5 |
|         2 |          7 |
|         3 |          9 |
|         4 |         11 |
|         5 |         13 |

The model learns the linear relationship:

\[
y = 2x + 3
\]

**Note:** The model is trained using input values from 1 to 5. The application slider allows values from 1 to 10, so predictions above 5 are extrapolations beyond the training data.

## Screenshot

![Application Screenshot](screenshots/app.jpeg)

## Learning Objectives

- Understand the basic workflow of a Machine Learning application.
- Learn how to train a Linear Regression model.
- Connect a trained model to a Streamlit interface.
- Generate predictions from user-provided input.
- Organize and maintain a Python project using Git and GitHub.

## License

This project is licensed under the Apache License 2.0. See the [LICENSE](LICENSE) file for details.
