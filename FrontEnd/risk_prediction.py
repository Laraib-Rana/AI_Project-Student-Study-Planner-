
import streamlit as st


def show_risk_prediction():

    # ---------------- RISK PREDICTION PAGE ----------------

    st.title("📊 Academic Risk Prediction")

    st.write(
        "Analyze your academic information and identify "
        "your risk of poor academic performance."
    )

    st.divider()

    # Check whether student information is available
    if "student_data" not in st.session_state:

        st.warning(
            "Please submit your academic information first "
            "from the Student Information page."
        )

    else:

        student_data = st.session_state["student_data"]

        st.subheader("📋 Your Academic Information")

        st.write(
            "Review your submitted information before "
            "starting the risk prediction."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Sessional Marks",
                f"{student_data['sessional_marks']}/30"
            )

            st.metric(
                "Weekly Study Time",
                student_data["studytime"]
            )

        with col2:
            st.metric(
                "Midterm Marks",
                f"{student_data['midterm_marks']}/30"
            )

            st.metric(
                "Previous Failures",
                student_data["failures"]
            )

        with col3:
            st.metric(
                "Classes Missed",
                student_data["absences"]
            )

        st.divider()

        st.subheader("🤖 Predict Academic Risk")

        st.write(
            "Click the button below to analyze your "
            "academic performance."
        )

        if st.button(
            "🔍 Predict Academic Risk",
            use_container_width=True,
            type="primary"
        ):

            # Temporary sample prediction
            # This will be replaced when Member 1's AI model is implemented

            total_marks = (
                student_data["sessional_marks"]
                + student_data["midterm_marks"]
            )

            if total_marks < 20 or student_data["failures"] >= 3:

                risk = "High"

                reasons = [
                    "Your combined examination marks are low.",
                    "Previous academic failures indicate a possible risk."
                ]

            elif total_marks < 40 or student_data["absences"] > 15:

                risk = "Medium"

                reasons = [
                    "Your academic marks need improvement.",
                    "Class absences may affect your performance."
                ]

            else:

                risk = "Low"

                reasons = [
                    "Your combined examination marks are satisfactory.",
                    "Your academic history indicates a lower risk."
                ]

            # Save temporary prediction
            st.session_state["risk_result"] = {
                "risk": risk,
                "reasons": reasons
            }

        # Display prediction result
        if "risk_result" in st.session_state:

            result = st.session_state["risk_result"]

            st.divider()

            st.subheader("📈 Prediction Result")

            if result["risk"] == "High":

                st.error("🔴 HIGH ACADEMIC RISK")

                st.write(
                    "Your academic information indicates "
                    "a high risk of poor academic performance."
                )

            elif result["risk"] == "Medium":

                st.warning("🟠 MEDIUM ACADEMIC RISK")

                st.write(
                    "Your academic information indicates "
                    "a moderate level of academic risk."
                )

            else:

                st.success("🟢 LOW ACADEMIC RISK")

                st.write(
                    "Your academic information indicates "
                    "a lower risk of poor academic performance."
                )

            st.markdown("### Reasons Behind the Result")

            for reason in result["reasons"]:
                st.write("•", reason)

            st.info(
                "This is a temporary sample prediction for "
                "frontend testing. The actual Decision Tree "
                "model will be connected later."
            )
