import streamlit as st
from streamlit_option_menu import option_menu

# Import individual page functions
from app_pages.dashboard import show_dashboard
from app_pages.student_information import show_student_information
from app_pages.risk_prediction import show_risk_prediction
from app_pages.study_planner import show_study_planner
from app_pages.weekly_timetable import show_weekly_timetable
from app_pages.visualizations import show_visualizations


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Smart Study Planner",
    page_icon="📚",
    layout="wide"
)
st.markdown("""
    <style>
        .block-container {
            padding-top: 1rem;
        }
    </style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR NAVIGATION ----------------

with st.sidebar:

    st.markdown(
        "<h2 style='color:#5146D8;'>📚 Smart Study Planner</h2>",
        unsafe_allow_html=True
    )

    st.caption("Academic Assistance System")

    st.divider()

    selected = option_menu(
        menu_title=None,

        options=[
            "Dashboard",
            "Student Information",
            "Risk Prediction",
            "Study Planner",
            "Weekly Timetable",
            "Visualizations"
        ],

        icons=[
            "house-door",
            "person-lines-fill",
            "graph-up-arrow",
            "calendar-check",
            "calendar-week",
            "bar-chart-line"
        ],

        default_index=0,
        orientation="vertical"
    )

    st.divider()
    st.caption("AI-Powered Academic Support")


# ---------------- DISPLAY SELECTED PAGE ----------------

if selected == "Dashboard":
    show_dashboard()

elif selected == "Student Information":
    show_student_information()

elif selected == "Risk Prediction":
    show_risk_prediction()

elif selected == "Study Planner":
    show_study_planner()

elif selected == "Weekly Timetable":
    show_weekly_timetable()

elif selected == "Visualizations":
    show_visualizations()
