# Student Performance Prediction System Using Machine Learning
Predicts final exam marks with a Random Forest in a Streamlit dashboard. The data is **synthetic**.

## Install and run (Python 3.12)
    python -m venv venv
    venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

Optional: `python generate_data.py` recreates the data and `python train_model.py` retrains.
For the report: `pip install reportlab`, then `python make_report.py`.
For new screenshots: `pip install playwright`, `playwright install chromium`, `python capture.py`.

## Files
app.py (dashboard), train_model.py (training), generate_data.py (data), student_performance.csv,
model.pkl, metrics.json, requirements.txt, make_report.py, Project_Report.pdf, capture.py, screenshots/

## Upload to GitHub
1. On github.com create a **Public** repository named `student-performance-prediction`, with no README.
2. In the project folder, replacing USERNAME:

       git init
       git add .
       git commit -m "Student performance prediction project"
       git branch -M main
       git remote add origin https://github.com/USERNAME/student-performance-prediction.git
       git push -u origin main

3. Open the repository link in a private window and check that the files and PDF are visible.
