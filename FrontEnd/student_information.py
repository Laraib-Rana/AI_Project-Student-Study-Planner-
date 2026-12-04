
import streamlit as st


def show_student_information():

    # ---------------- STUDENT INFORMATION PAGE ----------------

    st.title("🎓 Student Information")

    st.write(
        "Enter your academic details to evaluate your "
        "performance and predict your academic risk."
    )

    st.divider()

    st.subheader("Academic Information")

    with st.form("student_information_form"):

        # Examination marks
        st.markdown("### 📚 Examination Marks")

        col1, col2 = st.columns(2)

        with col1:
            sessional_marks = st.number_input(
                "Sessional Marks (Out of 30)",
                min_value=0,
                max_value=30,
                value=0,
                step=1
            )

        with col2:
            midterm_marks = st.number_input(
                "Previous Exam / Midterm Marks (Out of 30)",
                min_value=0,
                max_value=30,
                value=0,
                step=1
            )

        st.divider()

        # Other academic information
        st.markdown("### 📖 Study Information")

        col3, col4 = st.columns(2)

        with col3:
            studytime_label = st.selectbox(
                "Weekly Study Time",
                [
                    "Less than 2 hours",
                    "2 to 5 hours",
                    "5 to 10 hours",
                    "More than 10 hours"
                ]
            )

            failures = st.number_input(
                "Previous Failures",
                min_value=0,
                max_value=4,
                value=0,
                step=1
            )

        with col4:
            absences = st.number_input(
                "Total Classes Missed",
                min_value=0,
                max_value=100,
                value=0,
                step=1
            )

        st.divider()

        submitted = st.form_submit_button(
            "Submit Academic Information",
            use_container_width=True,
            type="primary"
        )

    # Process submitted information
    if submitted:

        # Convert weekly study time into dataset category
        studytime_mapping = {
            "Less than 2 hours": 1,
            "2 to 5 hours": 2,
            "5 to 10 hours": 3,
            "More than 10 hours": 4
        }

        # Store student information
        student_data = {
            "sessional_marks": sessional_marks,
            "midterm_marks": midterm_marks,
            "studytime": studytime_mapping[studytime_label],
            "failures": failures,
            "absences": absences
        }

        # Save data in session state
        st.session_state["student_data"] = student_data

        st.success(
            "Academic information submitted successfully!"
        )

        st.divider()

        st.subheader("Submitted Academic Information")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.metric(
                "Sessional Marks",
                f"{sessional_marks}/30"
            )

            st.metric(
                "Weekly Study Time",
                studytime_label
            )

        with result_col2:
            st.metric(
                "Previous Exam / Midterm",
                f"{midterm_marks}/30"
            )

            st.metric(
                "Previous Failures",
                failures
            )

        st.write("**Total Classes Missed:**", absences)

        st.info(
            "Your information has been saved and is ready "
            "for the academic risk prediction module."
        )
