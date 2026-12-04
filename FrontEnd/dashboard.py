
import streamlit as st


def show_dashboard():

    # ---------------- DASHBOARD PAGE ----------------

    st.title("📚 AI Smart Study Planner")

    st.subheader(
        "Academic Risk Prediction and Personalized Study Planning"
    )

    st.write(
        "Welcome! This system helps students understand "
        "their academic performance and manage study time."
    )

    st.divider()

    st.subheader("What can you do with this system?")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "🎓 **Academic Risk Prediction**\n\n"
            "Identify whether your academic risk is Low, Medium or High."
        )

    with col2:
        st.success(
            "📅 **Personalized Study Planning**\n\n"
            "Generate a study timetable based on your subjects and exams."
        )

    st.divider()

    st.subheader("How it works")

    st.write("1. Enter your academic information.")
    st.write("2. Get your academic risk prediction.")
    st.write("3. Enter your subjects and available study hours.")
    st.write("4. Generate your personalized weekly timetable.")
