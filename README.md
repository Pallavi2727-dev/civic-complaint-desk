# Civic Complaint Desk

Predicts the category of a civic complaint (Road, Garbage,
Drainage, Streetlight), suggests a priority and stores it.
Admin can view complaints and update their status.

## Tech
Python, Scikit-learn, Pandas, Streamlit, SQLite

## How it works
- TF-IDF + Logistic Regression predicts the category
- Keyword rules decide the priority
- Accuracy: 89.4% on 320 sample complaints (grouped 4-fold cross-validation)

## Run
    pip install pandas scikit-learn streamlit
    python make_data.py
    python -m streamlit run app.py

## Limitations
English only. Trained on sample data. Demo admin password.