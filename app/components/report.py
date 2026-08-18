import streamlit as st


def recommendation_card(message: str) -> None:
    with st.container(border=True):
        st.markdown("**System Recommendation**")
        st.write(message)
        st.caption("AI-generated signals support review. The final examination decision remains with the human reviewer.")


def human_review_panel(key_prefix: str = "human_review") -> dict:
    with st.container(border=True):
        st.markdown("**Human Review Decision**")
        st.caption("Select the final outcome after reviewing risk signals and evidence.")
        decision = st.radio(
            "Final decision",
            ["Cleared", "Warning", "Escalated"],
            horizontal=True,
            key=f"{key_prefix}_decision",
        )
        notes = st.text_area(
            "Reviewer notes",
            placeholder="Add observations, context, or policy references used for the final decision.",
            key=f"{key_prefix}_notes",
        )
        submitted = st.button("Submit Final Decision", type="primary", key=f"{key_prefix}_submit")

    return {"decision": decision, "notes": notes, "submitted": submitted}


def final_review_summary(decision: str, notes: str) -> None:
    with st.container(border=True):
        st.markdown("**Final Review Summary**")
        st.write(f"**Decision:** {decision}")
        st.write(notes if notes else "No reviewer notes have been added yet.")

