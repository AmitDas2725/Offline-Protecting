import streamlit as st


def page_header(title: str, subtitle: str = "", icon: str = "", badge: str | None = None) -> None:
    label = f"{icon} {title}".strip()
    left, right = st.columns([0.78, 0.22], vertical_alignment="center")
    with left:
        st.title(label)
        if subtitle:
            st.caption(subtitle)
    with right:
        if badge:
            st.markdown(f"**{badge}**")
    st.divider()


def section_header(title: str, subtitle: str = "", icon: str = "") -> None:
    label = f"{icon} {title}".strip()
    st.subheader(label)
    if subtitle:
        st.caption(subtitle)

