"""Streamlit dashboard. Run with: streamlit run app.py"""
import json
import joblib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="wide")

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()
df = pd.read_csv("student_performance.csv")
metrics = json.load(open("metrics.json"))
page = st.sidebar.radio("Menu", ["Home", "Predict", "Data Insights", "About"])

def category(score):
    if score >= 85: return "Excellent"
    if score >= 70: return "Good"
    if score >= 50: return "Average"
    return "Needs Improvement"

if page == "Home":
    st.title("🎓 Student Performance Prediction System")
    st.write("Estimate a student's final examination marks from study habits, "
             "using a Random Forest machine learning model.")
    a, b, c = st.columns(3)
    a.metric("Student records", len(df))
    b.metric("Test R²", f"{metrics['R2']:.3f}")
    c.metric("Test MAE (marks)", f"{metrics['MAE']:.2f}")
    st.info("Open **Predict** in the menu to try it. The data is synthetic, so results are for learning only.")

elif page == "Predict":
    st.title("Predict Final Marks")
    with st.form("student"):
        left, right = st.columns(2)
        hours = left.number_input("Study hours per day", 0.0, 12.0, 4.0, 0.5)
        attendance = left.number_input("Attendance (%)", 40.0, 100.0, 75.0, 1.0)
        previous = left.number_input("Previous exam marks (out of 100)", 20.0, 100.0, 60.0, 1.0)
        assignments = right.number_input("Assignments completed (out of 10)", 0, 10, 7)
        sleep = right.number_input("Sleep hours per day", 3.0, 11.0, 7.0, 0.5)
        submitted = st.form_submit_button("Predict Performance", type="primary")
    if submitted:
        row = pd.DataFrame([[hours, attendance, previous, assignments, sleep]],
                           columns=df.columns[:-1])
        score = float(model.predict(row)[0])
        a, b = st.columns(2)
        a.metric("Predicted examination score", f"{score:.1f} / 100")
        b.metric("Performance category", category(score))
        fig, ax = plt.subplots(figsize=(8, 2.8))
        ax.barh(["Previous marks", "Predicted marks", "Class average"],
                [previous, score, df.final_score.mean()], color=["#94a3b8", "#2563eb", "#f59e0b"])
        ax.set_xlim(0, 100)
        st.pyplot(fig)
        plt.close(fig)
        st.subheader("Improvement suggestions")
        tips = []
        if hours < 4: tips.append("Build up study time gradually towards 4 or more focused hours a day.")
        if attendance < 80: tips.append("Aim for at least 80% attendance.")
        if previous < 60: tips.append("Revise weak topics from the previous exam.")
        if assignments < 8: tips.append("Complete at least 8 of the 10 assignments.")
        if not 7 <= sleep <= 9: tips.append("Try to sleep 7 to 9 hours.")
        for tip in tips or ["Keep up your current routine and practise past papers."]:
            st.write("- " + tip)

elif page == "Data Insights":
    st.title("Data Insights")
    left, right = st.columns(2)
    fig, ax = plt.subplots()
    sns.histplot(df.final_score, kde=True, ax=ax)
    ax.set_title("Distribution of final marks")
    left.pyplot(fig)
    fig, ax = plt.subplots()
    sns.scatterplot(data=df, x="study_hours", y="final_score", ax=ax)
    ax.set_title("Study hours vs final marks")
    right.pyplot(fig)
    importance = pd.Series(model.named_steps["forest"].feature_importances_, index=df.columns[:-1])
    fig, ax = plt.subplots(figsize=(9, 3.5))
    importance.sort_values().plot.barh(ax=ax, title="Feature importance")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close("all")

else:
    st.title("About the Project")
    st.write("Built as an IBM AI & ML internship project with Python, Pandas, NumPy, "
             "Scikit-learn, Matplotlib, Seaborn, Streamlit and Joblib.")
    st.write("Categories: Excellent (85+), Good (70 to below 85), Average (50 to below 70), "
             "Needs Improvement (below 50).")
