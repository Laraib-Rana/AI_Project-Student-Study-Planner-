
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


def show_visualizations():

    # ---------------- VISUALIZATIONS PAGE ----------------

    st.title("📊 Student Analytics Dashboard")

    st.write(
        "Understand your academic performance, identify "
        "potential risks, and discover where improvement is needed."
    )

    st.divider()

    # Check student information
    if "student_data" not in st.session_state:

        st.info(
            "Please submit your information on the "
            "Student Information page first."
        )

    else:

        student = st.session_state["student_data"]

        # ---------------- GET STUDENT DATA ----------------

        sessional = student["sessional_marks"]
        midterm = student["midterm_marks"]
        studytime = student["studytime"]
        failures = student["failures"]
        absences = student["absences"]

        # ---------------- CALCULATE INDICATORS ----------------

        # Academic performance percentage
        performance = ((sessional + midterm) / 60) * 100

        # Normalize other academic factors
        performance_gap = 100 - performance

        failure_score = min((failures / 4) * 100, 100)

        absence_score = min((absences / 30) * 100, 100)

        # Lower study time means greater improvement is needed
        study_scores = {
            1: 100,
            2: 70,
            3: 35,
            4: 10
        }

        study_score = study_scores.get(studytime, 50)

        # Preliminary risk indicator
        risk = (
            performance_gap * 0.45
            + failure_score * 0.25
            + absence_score * 0.15
            + study_score * 0.15
        )

        # Preliminary effort-required indicator
        effort = (
            performance_gap * 0.40
            + study_score * 0.25
            + failure_score * 0.20
            + absence_score * 0.15
        )

        risk = round(max(0, min(risk, 100)), 1)
        performance = round(max(0, min(performance, 100)), 1)
        effort = round(max(0, min(effort, 100)), 1)

        # ---------------- GAUGE CHART FUNCTION ----------------

        def create_gauge(title, value, color):

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=value,

                    number={
                        "suffix": "%",
                        "font": {
                            "size": 34,
                            "color": "#30364A"
                        }
                    },

                    title={
                        "text": title,
                        "font": {
                            "size": 17,
                            "color": "#30364A"
                        }
                    },

                    gauge={
                        "axis": {
                            "range": [0, 100],
                            "tickwidth": 2,
                            "tickcolor": "#454B5A",
                            "tickfont": {
                                "color": "#454B5A",
                                "size": 12
                            }
                        },

                        "bar": {
                            "color": color,
                            "thickness": 0.28
                        },

                        "bgcolor": "#FFFFFF",
                        "borderwidth": 1,
                        "bordercolor": "#E5E7EB",

                        "steps": [
                            {
                                "range": [0, 100],
                                "color": "#F3F4F6"
                            }
                        ]
                    }
                )
            )

            fig.update_layout(
                height=260,
                margin=dict(l=25, r=25, t=65, b=20),
                paper_bgcolor="white",
                font_color="#30364A"
            )

            return fig

        # ---------------- MAIN INDICATORS ----------------

        st.subheader("🎯 Your Academic Indicators")

        col1, col2, col3 = st.columns(
            [1, 1, 1],
            gap="small"
        )

        with col1:

            with st.container(border=True, height=450):

                st.markdown("### 🔴 Failure Risk")

                st.plotly_chart(
                    create_gauge(
                        "Preliminary Risk Indicator",
                        risk,
                        "#EF4444"
                    ),
                    use_container_width=True,
                    key="risk_gauge"
                )

                if risk < 35:
                    st.success("Lower risk indicator")
                elif risk < 65:
                    st.warning("Moderate risk indicator")
                else:
                    st.error("Higher risk indicator")

        with col2:

            with st.container(border=True, height=450):

                st.markdown("### 🟢 Academic Performance")

                st.plotly_chart(
                    create_gauge(
                        "Marks Achievement",
                        performance,
                        "#22A06B"
                    ),
                    use_container_width=True,
                    key="performance_gauge"
                )

                if performance >= 75:
                    st.success("Strong performance")
                elif performance >= 50:
                    st.info("Room for improvement")
                else:
                    st.warning("More improvement needed")

        with col3:

            with st.container(border=True, height=450):

                st.markdown("### 🟣 Effort Required")

                st.plotly_chart(
                    create_gauge(
                        "Improvement Effort",
                        effort,
                        "#8B5CF6"
                    ),
                    use_container_width=True,
                    key="effort_gauge"
                )

                if effort < 35:
                    st.success("Maintain your current effort")
                elif effort < 65:
                    st.warning("Some extra effort is needed")
                else:
                    st.error("More consistent effort is needed")

        st.caption(
            "Note: Risk and effort percentages are preliminary "
            "project-defined indicators, not verified failure "
            "probabilities or scientific measurements."
        )

        st.divider()

        # ---------------- ACADEMIC PERFORMANCE GRAPH ----------------

        st.subheader("📚 Academic Performance Analysis")

        marks_data = pd.DataFrame({
            "Assessment": [
                "Sessional",
                "Midterm"
            ],

            "Obtained Marks": [
                sessional,
                midterm
            ],

            "Maximum Marks": [
                30,
                30
            ]
        })

        fig_marks = go.Figure()

        fig_marks.add_trace(
            go.Bar(
                x=marks_data["Assessment"],
                y=marks_data["Maximum Marks"],
                name="Maximum Marks",
                marker_color="#E5E7EB"
            )
        )

        fig_marks.add_trace(
            go.Bar(
                x=marks_data["Assessment"],
                y=marks_data["Obtained Marks"],
                name="Obtained Marks",
                marker_color=["#A78BFA", "#60A5FA"],
                text=marks_data["Obtained Marks"],
                textposition="outside",
                textfont=dict(
                    size=15,
                    color="#30364A"
                )
            )
        )

        fig_marks.update_layout(
            title="Obtained Marks vs Maximum Marks",
            barmode="group",
            yaxis=dict(
                title="Marks",
                range=[0, 36],
                tickfont=dict(color="#30364A", size=13),
                title_font=dict(color="#30364A")
            ),
            xaxis=dict(
                title="Assessment",
                tickfont=dict(color="#30364A", size=13),
                title_font=dict(color="#30364A")
            ),
            legend=dict(
                font=dict(color="#30364A", size=12)
            ),
            plot_bgcolor="white",
            paper_bgcolor="white",
            margin=dict(t=65, b=50)
        )

        st.plotly_chart(
            fig_marks,
            use_container_width=True
        )

        st.divider()

        # ---------------- STUDY HABITS ----------------

        st.subheader("⏰ Study Habits and Academic History")

        study_labels = {
            1: "Less than 2 hours",
            2: "2 to 5 hours",
            3: "5 to 10 hours",
            4: "More than 10 hours"
        }

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### 📖 Weekly Study Time")

            st.metric(
                "Your Study Category",
                study_labels.get(studytime, "Not available")
            )

            st.caption(
                "Your selected study-time category from "
                "the Student Information page."
            )

        with col2:

            st.markdown("#### 📉 Academic History")

            history_data = pd.DataFrame({
                "Category": [
                    "Previous Failures",
                    "Absences"
                ],

                "Count": [
                    failures,
                    absences
                ]
            })

            fig_history = px.bar(
                history_data,
                x="Category",
                y="Count",
                color="Category",
                text="Count",
                color_discrete_map={
                    "Previous Failures": "#F59E0B",
                    "Absences": "#F87171"
                }
            )

            fig_history.update_traces(
                textposition="outside",
                textfont=dict(
                    size=14,
                    color="#30364A"
                )
            )

            fig_history.update_layout(
                title="Previous Failures and Absences",
                showlegend=False,
                yaxis=dict(
                    title="Count",
                    rangemode="tozero",
                    tickfont=dict(color="#30364A", size=12)
                ),
                xaxis=dict(
                    tickfont=dict(color="#30364A", size=12)
                ),
                plot_bgcolor="white",
                paper_bgcolor="white"
            )

            st.plotly_chart(
                fig_history,
                use_container_width=True
            )

        st.divider()

        # ---------------- IMPROVEMENT SUGGESTIONS ----------------

        st.subheader("💡 Areas for Improvement")

        if performance < 50:
            st.warning(
                "📚 Focus on improving your assessment marks "
                "through regular revision and practice."
            )

        if studytime <= 2:
            st.info(
                "⏰ Try increasing your weekly study time "
                "and follow a consistent routine."
            )

        if failures > 0:
            st.warning(
                "📖 Review subjects in which you previously "
                "experienced academic difficulties."
            )

        if absences > 10:
            st.info(
                "🏫 Try to improve attendance and avoid "
                "unnecessary absences."
            )

        if (
            performance >= 50
            and studytime > 2
            and failures == 0
            and absences <= 10
        ):
            st.success(
                "🌟 Your current academic indicators look "
                "encouraging. Keep maintaining your routine!"
            )
