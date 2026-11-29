# Heart Disease Risk Dashboard

An interactive **Streamlit** dashboard for predicting the risk of heart disease,
built as **Assignment #2** of the Machine Learning course.

## Project Overview

- **Problem type:** Classification
- **Topic:** Heart Disease Risk Prediction (real-world healthcare problem)
- **Dataset:** UCI Heart Disease / Kaggle Heart Disease Dataset
  (publicly available — https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)
- **Current stage:** Initial dashboard with authentication. Model training
  will be added in the final project (dummy data / simulated predictions are
  used for now).

## Features

- **Login page** — users must login before accessing the dashboard
- **Signup page** — registration with input validation
- **Database integration** — user records stored in a SQLite database,
  passwords securely hashed with PBKDF2-SHA256 (never stored in plain text)
- **Dashboard pages** — Dataset Overview, Data Trends, Risk Prediction
  (simulated) and About

## Project Structure

```
heart-disease-dashboard/
├── app.py           # Main Streamlit application (entry point)
├── auth.py          # Login and signup forms with input validation
├── database.py      # SQLite database + password hashing
├── dashboard.py     # Dashboard pages (overview, trends, prediction)
├── requirements.txt # Python dependencies
├── .gitignore       # Files excluded from git
└── README.md        # This file
```

## Setup and Installation

1. **Clone the repository**

   ```bash
   git clone <your-repository-link>
   cd heart-disease-dashboard
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac / Linux
   ```

3. **Install the dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit application**

   ```bash
   streamlit run app.py
   ```

5. Open the URL shown in the terminal (usually http://localhost:8501),
   **sign up** for an account, then **login** to explore the dashboard.

## Security Notes

- Passwords are hashed with **PBKDF2-SHA256 + unique salt** before storage.
- The database file (`users.db`) and the virtual environment (`.venv/`) are
  excluded from git via `.gitignore`.
- No passwords, API keys, `.env` files or real user records are uploaded
  to this repository.
