import json

import streamlit as st

from components.header import page_header, section_header
from components.metrics import metric_row
from components.report import final_review_summary, recommendation_card
from components.status import risk_indicator, status_badge
from components.timeline import event_timeline
from mock_data import SAMPLE_SESSION


st.set_page_config(page_title="Results / Final Report", page_icon="RP", layout="wide")


def report_payload(session_data: dict) -> dict:
    return {
        "student": {
            "student_name": session_data["student_name"],
            "student_id": session_data["student_id"],
        },
        "session": {
            "session_id": session_data["session_id"],
            "status": session_data["status"],
            "duration": session_data["duration"],
        },
        "risk_score": session_data["risk_score"],
        "identity_confidence": session_data["identity_confidence"],
        "flagged_events": session_data["events"],
        "system_recommendation": session_data["recommendation"],
        "human_reviewer_decision": session_data["reviewer_decision"],
        "reviewer_notes": session_data["reviewer_notes"],
    }


def main() -> None:
    session_data = SAMPLE_SESSION
    page_header(
        "Results / Final Report",
        "A concise final report for examination review and portfolio demonstration.",
        badge="Report",
    )

    with st.container(border=True):
        left, right = st.columns([0.75, 0.25], vertical_alignment="center")
        with left:
            st.markdown(f"### {session_data['student_name']}")
            st.caption(f"{session_data['student_id']} · {session_data['session_id']}")
        with right:
            status_badge(session_data["status"])

    metric_row(
        [
            {"label": "Risk Score", "value": f"{session_data['risk_score']}/100"},
            {"label": "Identity Confidence", "value": f"{session_data['identity_confidence']}%"},
            {"label": "Flagged Events", "value": len(session_data["events"])},
            {"label": "Duration", "value": session_data["duration"]},
        ]
    )

    risk_indicator(
        session_data["risk_score"],
        "The score combines future identity, object, and event signals into a review priority.",
    )

    tab_summary, tab_events, tab_export = st.tabs(["Summary", "Flagged Events", "Download"])
    with tab_summary:
        section_header("Evidence Summary")
        with st.container(border=True):
            st.write("Evidence frames are not attached yet because the video-processing backend is pending.")
            st.write("Current report uses structured sample events for frontend review.")
        recommendation_card(session_data["recommendation"])
        final_review_summary(session_data["reviewer_decision"], session_data["reviewer_notes"])

    with tab_events:
        event_timeline(session_data["events"])

    with tab_export:
        payload = report_payload(session_data)
        st.download_button(
            "Download Report JSON",
            data=json.dumps(payload, indent=2),
            file_name=f"{session_data['session_id']}_report.json",
            mime="application/json",
        )


if __name__ == "__main__":
    main()

