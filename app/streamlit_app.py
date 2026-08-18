from pathlib import Path

import streamlit as st

from components.header import page_header, section_header
from components.metrics import metric_row
from components.status import risk_level, status_badge
from mock_data import DASHBOARD_COUNTS, RECENT_SESSIONS


st.set_page_config(
    page_title="Offline AI Proctoring",
    page_icon="OP",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_global_styles() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar() -> None:
    with st.sidebar:
        st.markdown("## Offline AI Proctoring")
        st.caption("Offline exam monitoring and review")
        st.page_link("streamlit_app.py", label="Dashboard")
        st.page_link("pages/enrollment.py", label="Student Enrollment")
        st.page_link("pages/exam_session.py", label="Exam Session Review")
        st.page_link("pages/results.py", label="Results / Final Report")
        st.divider()
        st.caption("Frontend demo mode")


def risk_distribution() -> None:
    low = sum(1 for session in RECENT_SESSIONS if risk_level(session["risk_score"]) == "Low")
    medium = sum(1 for session in RECENT_SESSIONS if risk_level(session["risk_score"]) == "Medium")
    high = sum(1 for session in RECENT_SESSIONS if risk_level(session["risk_score"]) == "High")

    with st.container(border=True):
        st.markdown("**Risk Distribution**")
        st.caption("Based on current sample sessions")
        st.progress(low / len(RECENT_SESSIONS), text=f"Low risk: {low}")
        st.progress(medium / len(RECENT_SESSIONS), text=f"Medium risk: {medium}")
        st.progress(high / len(RECENT_SESSIONS), text=f"High risk: {high}")


def recent_sessions() -> None:
    with st.container(border=True):
        st.markdown("**Recent Examination Sessions**")
        if not RECENT_SESSIONS:
            st.info("No examination sessions are available yet. Processed backend output will appear here.")
            return

        for session in RECENT_SESSIONS:
            cols = st.columns([0.2, 0.26, 0.16, 0.18, 0.2], vertical_alignment="center")
            cols[0].write(session["session_id"])
            cols[1].write(f"{session['student_name']} ({session['student_id']})")
            cols[2].write(f"{session['risk_score']}/100")
            cols[3].write(f"{session['flagged_events']} events")
            with cols[4]:
                status_badge(session["status"])


def quick_actions() -> None:
    with st.container(border=True):
        st.markdown("**Quick Actions**")
        col1, col2, col3 = st.columns(3)
        col1.page_link("pages/enrollment.py", label="Enroll Student")
        col2.page_link("pages/exam_session.py", label="Review Session")
        col3.page_link("pages/results.py", label="View Results")


def main() -> None:
    apply_global_styles()
    sidebar()

    page_header(
        "Offline AI Proctoring",
        "Review recorded exam sessions, assess proctoring risk, and support final human decisions.",
        icon="",
        badge="Dashboard",
    )

    metric_row(
        [
            {"label": "Enrolled Students", "value": DASHBOARD_COUNTS["enrolled_students"]},
            {"label": "Recent Sessions", "value": DASHBOARD_COUNTS["recent_sessions"]},
            {"label": "Needs Review", "value": DASHBOARD_COUNTS["needs_review"]},
            {"label": "High Risk", "value": DASHBOARD_COUNTS["high_risk"]},
        ]
    )

    section_header("Dashboard Overview", "Current review workload and recent proctoring activity.")
    left, right = st.columns([0.62, 0.38])
    with left:
        recent_sessions()
    with right:
        risk_distribution()
        quick_actions()

    data_path = Path("data/enrollment")
    if not data_path.exists():
        st.info("No local enrollment directory exists yet. It will be created when the first student is enrolled.")


if __name__ == "__main__":
    main()

