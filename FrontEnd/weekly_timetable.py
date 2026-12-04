
import streamlit as st


def show_weekly_timetable():

    # ---------------- WEEKLY TIMETABLE PAGE ----------------

    st.title("🗓️ Your Weekly Study Timetable")

    st.write(
        "Your weekly study routine, organized in colorful "
        "cards to help you stay focused and consistent."
    )

    st.divider()

    if "study_plan_inputs" not in st.session_state:

        st.info(
            "Please visit the Study Planner page and generate "
            "your study plan first."
        )

    else:

        plan = st.session_state["study_plan_inputs"]

        subjects = plan["subjects"]
        daily_hours = plan["daily_hours"]
        study_days = plan["study_days"]

        # ---------------- SUMMARY CARDS ----------------

        st.subheader("📊 Weekly Overview")

        total_hours = daily_hours * len(study_days)

        summary_colors = [
            "#D8C5FF",
            "#B9DEFF",
            "#BCEBD0"
        ]

        summary_text_colors = [
            "#493276",
            "#24547F",
            "#245C3E"
        ]

        col1, col2, col3 = st.columns(3)

        summary_data = [
            ("📚 Subjects", len(subjects), "Total Added Subjects"),
            ("⏰ Daily Hours", f"{daily_hours} hrs", "Available Study Time"),
            ("📅 Weekly Hours", f"{total_hours} hrs", "Total Available Time")
        ]

        for i, col in enumerate([col1, col2, col3]):

            with col:

                with st.container(border=True):

                    st.markdown(
                        f"""
                        <div style="
                            background-color:{summary_colors[i]};
                            padding:16px;
                            border-radius:12px;
                            text-align:center;
                        ">
                            <h4 style="color:{summary_text_colors[i]};">
                                {summary_data[i][0]}
                            </h4>
                            <h2 style="color:{summary_text_colors[i]};">
                                {summary_data[i][1]}
                            </h2>
                            <p style="color:#777777;">
                                {summary_data[i][2]}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

        st.divider()

        # ---------------- WEEKLY SCHEDULE ----------------

        st.subheader("🌈 Your Weekly Schedule")

        st.caption(
            "Temporary timetable preview. The final schedule "
            "will be generated using Member 2's algorithm."
        )

        # Different solid pastel colors for each day
        day_colors = [
            "#C3A2F8",
            "#A7D4FC",
            "#A8FCC7",
            "#FAD3B9",
            "#FCB1CD",
            "#F8E7AB",
            "#C6FDF8"
        ]

        for index, day in enumerate(study_days):

            day_subjects = [
                subjects[i]
                for i in range(len(subjects))
                if i % len(study_days) == index
            ]

            color = day_colors[index % len(day_colors)]

            # Create subject details
            subject_details = ""

            if len(day_subjects) == 0:

                subject_details = """
                    <p>No subjects assigned for this day.</p>
                """

            else:

                for subject in day_subjects:

                    subject_details += f"""
                        <hr style="border:0; border-top:1px solid #99999955;">

                        <h4>📘 {subject['name']}</h4>

                        <p><b>Priority:</b> {subject['priority']}</p>

                        <p><b>Difficulty:</b> {subject['difficulty']}</p>

                        <p><b>Exam Date:</b> {subject['exam_date']}</p>
                    """

            # Render the complete colorful day card
            st.html(
                f"""
                <div style="
                    background-color: {color};
                    padding: 22px;
                    border-radius: 16px;
                    margin: 12px 0;
                    color: #30364A;
                    text-align: left;
                    font-family: sans-serif;
                ">

                    <h3 style="margin: 0 0 8px 0;">
                        📅 {day}
                    </h3>

                    <p style="margin: 0 0 15px 0;">
                        ⏰ Available Study Time: {daily_hours} hours
                    </p>

                    {subject_details}

                </div>
                """
            )

        st.divider()

        # ---------------- STUDY REMINDER ----------------

        st.subheader("💡 Study Reminder")

        with st.container(border=True):

            st.markdown("### ✨ Stay Consistent!")

            st.write(
                "Follow your study routine, revise regularly, "
                "take short breaks, and keep moving towards "
                "your academic goals."
            )
