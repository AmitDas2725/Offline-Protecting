import streamlit as st


def metric_card(label: str, value: str | int, help_text: str | None = None, delta: str | None = None) -> None:
    with st.container(border=True):
        st.metric(label=label, value=value, delta=delta, help=help_text)


def metric_row(metrics: list[dict]) -> None:
    columns = st.columns(len(metrics))
    for column, item in zip(columns, metrics):
        with column:
            metric_card(
                label=item["label"],
                value=item["value"],
                help_text=item.get("help"),
                delta=item.get("delta"),
            )

