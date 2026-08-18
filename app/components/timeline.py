import streamlit as st

from components.status import risk_badge


def event_timeline(events: list[dict]) -> None:
    if not events:
        st.info("No flagged events are available for this session.")
        return

    for event in events:
        with st.container(border=True):
            left, middle, right = st.columns([0.16, 0.62, 0.22], vertical_alignment="center")
            with left:
                st.markdown(f"**{event['time']}**")
            with middle:
                st.markdown(f"**{event['event']}**")
                st.caption(event.get("description", ""))
            with right:
                risk_badge(event.get("severity", "Low"))

