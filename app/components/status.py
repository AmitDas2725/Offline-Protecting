import streamlit as st


RISK_COLORS = {
    "Low": "#2e7d32",
    "Medium": "#b26a00",
    "High": "#c62828",
}

STATUS_COLORS = {
    "Pending Review": "#546e7a",
    "Pending": "#546e7a",
    "Cleared": "#2e7d32",
    "Warning": "#b26a00",
    "Escalated": "#c62828",
}


def risk_level(score: int) -> str:
    if score >= 70:
        return "High"
    if score >= 40:
        return "Medium"
    return "Low"


def status_badge(label: str) -> None:
    color = STATUS_COLORS.get(label, "#546e7a")
    st.markdown(
        f"""
        <span style="
            display:inline-block;
            padding:0.25rem 0.65rem;
            border-radius:999px;
            color:white;
            background:{color};
            font-size:0.85rem;
            font-weight:600;">
            {label}
        </span>
        """,
        unsafe_allow_html=True,
    )


def risk_badge(level: str) -> None:
    color = RISK_COLORS.get(level, "#546e7a")
    st.markdown(
        f"""
        <span style="
            display:inline-block;
            padding:0.25rem 0.65rem;
            border-radius:999px;
            color:white;
            background:{color};
            font-size:0.85rem;
            font-weight:600;">
            {level} Risk
        </span>
        """,
        unsafe_allow_html=True,
    )


def risk_indicator(score: int, explanation: str = "") -> None:
    level = risk_level(score)
    with st.container(border=True):
        left, right = st.columns([0.7, 0.3], vertical_alignment="center")
        with left:
            st.markdown("**Risk Assessment**")
            st.progress(score / 100, text=f"{score}/100")
            if explanation:
                st.caption(explanation)
        with right:
            risk_badge(level)

