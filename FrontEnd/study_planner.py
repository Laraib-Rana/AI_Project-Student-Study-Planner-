import streamlit as st
def show_study_planner():

    # ---------------- STUDY PLANNER PAGE ----------------

    st.title("📅 Personalized Study Planner")

    st.write(
        "Organize your subjects, manage exam deadlines, "
        "and plan your daily study routine."
    )

    st.divider()

    # Initialize subject list
    if "subjects" not in st.session_state:
        st.session_state["subjects"] = []

    # ---------------- ADD SUBJECT ----------------

    st.subheader("📚 Manage Your Subjects")

    st.write("Add the subjects you want to include in your study plan.")

    col1, col2 = st.columns(2)

    with col1:
        subject_name = st.text_input(
            "Subject Name",
            placeholder="e.g. Artificial Intelligence",
            key="subject_name_input"
        )

        priority = st.selectbox(
            "Subject Priority",
            ["High", "Medium", "Low"],
            key="subject_priority_input"
        )

    with col2:
        difficulty = st.select_slider(
            "Subject Difficulty",
            options=["Easy", "Moderate", "Difficult"],
            value="Moderate",
            key="subject_difficulty_input"
        )

        exam_date = st.date_input(
            "Upcoming Exam Date",
            key="subject_exam_date_input"
        )

    if st.button(
        "➕ Add Subject",
        type="primary",
        use_container_width=True
    ):

        if subject_name.strip() == "":
            st.warning("Please enter a subject name.")

        elif any(
            subject["name"].lower() == subject_name.strip().lower()
            for subject in st.session_state["subjects"]
        ):
            st.warning("This subject has already been added.")

        else:
            st.session_state["subjects"].append({
                "name": subject_name.strip(),
                "priority": priority,
                "difficulty": difficulty,
                "exam_date": exam_date
            })

            st.success(
                f"{subject_name.strip()} added successfully!"
            )

            st.rerun()

    st.divider()

    # ---------------- DISPLAY ADDED SUBJECTS ----------------

    st.subheader("📝 Your Added Subjects")

    if len(st.session_state["subjects"]) == 0:

        st.info(
            "You haven't added any subjects yet. "
            "Start by adding your first subject above."
        )

    else:

        st.write(
            f"Total Subjects: {len(st.session_state['subjects'])}"
        )

        remove_index = None

        for i, subject in enumerate(st.session_state["subjects"]):

            col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

            with col1:
                st.markdown(f"**📘 {subject['name']}**")

            with col2:
                st.write(f"Priority: {subject['priority']}")

            with col3:
                st.write(f"Difficulty: {subject['difficulty']}")

            with col4:
                if st.button("🗑️", key=f"remove_subject_{i}"):
                    remove_index = i

            st.caption(f"Exam Date: {subject['exam_date']}")

            st.divider()

        if remove_index is not None:

            removed_subject = st.session_state["subjects"].pop(
                remove_index
            )

            st.success(
                f"{removed_subject['name']} removed successfully."
            )

            st.rerun()

    # ---------------- STUDY AVAILABILITY ----------------

    st.subheader("⏰ Study Availability")

    col1, col2 = st.columns(2)

    with col1:
        daily_hours = st.slider(
            "How many hours can you study daily?",
            min_value=1,
            max_value=12,
            value=3
        )

    with col2:
        study_days = st.multiselect(
            "Select your available study days",
            [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ],
            default=[
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday"
            ]
        )

    # ---------------- STUDY PLAN SUMMARY ----------------

    st.divider()

    st.subheader("📊 Your Study Plan Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Subjects",
            len(st.session_state["subjects"])
        )

    with col2:
        st.metric(
            "Daily Study Hours",
            f"{daily_hours} hrs"
        )

    with col3:
        st.metric(
            "Available Days",
            len(study_days)
        )

    # ---------------- GENERATE STUDY PLAN ----------------

    st.divider()

    if st.button(
        "🚀 Generate My Study Plan",
        type="primary",
        use_container_width=True
    ):

        if len(st.session_state["subjects"]) == 0:

            st.warning("Please add at least one subject first.")

        elif len(study_days) == 0:

            st.warning("Please select at least one study day.")

        else:

            st.session_state["study_plan_inputs"] = {
                "subjects": st.session_state["subjects"].copy(),
                "daily_hours": daily_hours,
                "study_days": study_days.copy()
            }

            st.success("Your study information has been saved!")

            st.info(
                "Your information is ready for the personalized "
                "study scheduling algorithm. The actual timetable "
                "will be generated when Member 2's module is connected."
            )
