import streamlit as st
import pickle
import sqlite3
import matplotlib.pyplot as plt

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(page_title="AI Student Performance System")

# -----------------------
# LOAD MODEL & FILES
# -----------------------
model = pickle.load(open("student_model.pkl", "rb"))
scores = pickle.load(open("model_scores.pkl", "rb"))
cm = pickle.load(open("confusion_matrix.pkl", "rb"))

# -----------------------
# DATABASE CONNECTION
# -----------------------
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    study_hours INTEGER,
    attendance INTEGER,
    previous_marks INTEGER,
    assignments INTEGER,
    prediction TEXT
)
""")
conn.commit()

# -----------------------
# SESSION STATE
# -----------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

# -----------------------
# LOGIN PAGE
# -----------------------
if not st.session_state.logged_in:

    st.title("🔐 Login")

    role = st.selectbox("Select Role", ["Student", "Admin"])
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if role == "Admin" and username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.session_state.role = "Admin"

        elif role == "Student" and username != "" and password != "":
            st.session_state.logged_in = True
            st.session_state.role = "Student"

        else:
            st.error("Invalid Credentials")

        st.rerun()

# -----------------------
# AFTER LOGIN
# -----------------------
else:

    st.sidebar.write(f"Logged in as: {st.session_state.role}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.rerun()

    # =========================
    # STUDENT VIEW
    # =========================
    if st.session_state.role == "Student":

        st.title("🎓 Student Performance Prediction")

        study_hours = st.slider("Study Hours per Day", 0, 12)
        attendance = st.slider("Attendance (%)", 0, 100)
        previous_marks = st.slider("Previous Marks", 0, 100)
        assignments = st.slider("Assignments Completed", 0, 10)

        if st.button("Predict"):

            features = [[study_hours, attendance, previous_marks, assignments]]
            prediction = model.predict(features)

            prob = model.predict_proba(features)[0][1]

            if prediction[0] == 1:
                prediction_text = "PASS"
                st.success("✅ Student will PASS")
            else:
                prediction_text = "FAIL"
                st.error("❌ Student will FAIL")

            st.write(f"📈 Probability of Passing: {prob*100:.2f}%")

            # Save to database
            cursor.execute("""
                INSERT INTO records VALUES (?, ?, ?, ?, ?)
            """, (study_hours, attendance, previous_marks, assignments, prediction_text))
            conn.commit()

    # =========================
    # ADMIN VIEW
    # =========================
    elif st.session_state.role == "Admin":

        st.title("📊 Admin Dashboard")

        # Model Comparison
        st.subheader("📊 Model Comparison")
        fig, ax = plt.subplots()
        ax.bar(scores.keys(), scores.values())
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # Confusion Matrix
        st.subheader("📌 Confusion Matrix")
        fig2, ax2 = plt.subplots()
        ax2.matshow(cm)
        st.pyplot(fig2)

        # Database Records
        st.subheader("📂 Stored Predictions")
        cursor.execute("SELECT * FROM records")
        rows = cursor.fetchall()

        for row in rows:
            st.write(row)