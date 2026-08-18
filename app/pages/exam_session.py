import streamlit as st

from components.header import page_header, section_header
from components.metrics import metric_row
from components.report import human_review_panel, recommendation_card
from components.status import risk_indicator, status_badge
from components.timeline import event_timeline
from mock_data import SAMPLE_SESSION


st.set_page_config(page_title="Exam Session Review", page_icon="RV", layout="wide")


def session_header(session_data: dict) -> None:
    with st.container(border=True):
        left, right = st.columns([0.75, 0.25], vertical_alignment="center")
        with left:
            st.markdown(f"### {session_data['student_name']}")
            st.caption(f"{session_data['student_id']} · {session_data['session_id']}")
        with right:
            status_badge(session_data["status"])


def video_placeholder() -> None:
    with st.container(border=True):
        section_header("Recorded Exam Video")
        st.info("Video processing will be connected here when the video-processing module is ready.")
        st.caption("This frontend placeholder is intentionally not running video analysis.")
        # TODO:
        # Connect the recorded exam video and video-processing
        # pipeline here when the backend module is ready.


def evidence_cards(events: list[dict]) -> None:
    columns = st.columns(3)
    for column, event in zip(columns, events):
        with column:
            with st.container(border=True):
                st.markdown(f"**{event['event']}**")
                st.caption(f"Severity: {event['severity']}")
                st.write("Evidence frame placeholder")
                st.info("Actual evidence frames will be supplied by the future video-processing backend.")


def main() -> None:
    session_data = SAMPLE_SESSION
    page_header(
        "Exam Session Review",
        "Inspect risk signals, sample evidence, and submit the human review decision.",
        badge="Human review",
    )

    session_header(session_data)

    section_header("Session Overview")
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
        "Medium risk indicates that observable events should be reviewed before the final decision.",
    )

    video_placeholder()

    tab_events, tab_evidence, tab_review = st.tabs(["Event Timeline", "Evidence", "Human Review"])
    with tab_events:
        event_timeline(session_data["events"])
    with tab_evidence:
        evidence_cards(session_data["events"])
    with tab_review:
        recommendation_card(session_data["recommendation"])
        review = human_review_panel("session_review")
        if review["submitted"]:
            st.success(f"Final decision submitted: {review['decision']}")
            if review["notes"]:
                st.write(review["notes"])


if __name__ == "__main__":
    main()

