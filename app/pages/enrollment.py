import json
from datetime import datetime
from pathlib import Path

import streamlit as st

from components.header import page_header, section_header


st.set_page_config(page_title="Student Enrollment", page_icon="EN", layout="wide")

ENROLLMENT_ROOT = Path("data/enrollment")


def save_enrollment(student_id: str, student_name: str, course: str, uploaded_images: list) -> dict:
    student_dir = ENROLLMENT_ROOT / student_id
    student_dir.mkdir(parents=True, exist_ok=True)

    image_names = []
    for image in uploaded_images:
        safe_name = Path(image.name).name
        destination = student_dir / safe_name
        destination.write_bytes(image.getbuffer())
        image_names.append(safe_name)

    enrollment = {
        "student_id": student_id,
        "student_name": student_name,
        "course": course,
        "reference_images": image_names,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    (student_dir / "enrollment.json").write_text(json.dumps(enrollment, indent=2), encoding="utf-8")
    return enrollment


def validate_enrollment(student_id: str, student_name: str, uploaded_images: list) -> list[str]:
    errors = []
    if not student_id.strip():
        errors.append("Student ID is required.")
    if not student_name.strip():
        errors.append("Student name is required.")
    if len(uploaded_images) < 2:
        errors.append("Upload at least 2 reference images.")
    if len(uploaded_images) > 3:
        errors.append("Upload no more than 3 reference images.")
    return errors


def main() -> None:
    page_header(
        "Student Enrollment",
        "Register a student and collect reference images for future identity verification.",
        badge="Frontend collection",
    )

    with st.container(border=True):
        section_header("Student Information")
        col1, col2 = st.columns(2)
        student_id = col1.text_input("Student ID", placeholder="STU001")
        student_name = col2.text_input("Student Name", placeholder="Amit Das")
        course = st.text_input("Exam or Course", placeholder="Data Structures Midterm")

    with st.container(border=True):
        section_header("Reference Images", "Upload 2 to 3 clear JPG, JPEG, or PNG images.")
        uploaded_images = st.file_uploader(
            "Reference face images",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
        )
        uploaded_images = uploaded_images or []
        st.caption(f"{len(uploaded_images)} image(s) uploaded")

        if uploaded_images:
            preview_columns = st.columns(min(len(uploaded_images), 3))
            for column, image in zip(preview_columns, uploaded_images):
                with column:
                    st.image(image, caption=image.name, use_container_width=True)

    errors = validate_enrollment(student_id, student_name, uploaded_images)
    if errors:
        for error in errors:
            st.warning(error)

    if st.button("Save Enrollment", type="primary", disabled=bool(errors)):
        enrollment = save_enrollment(student_id.strip(), student_name.strip(), course.strip(), uploaded_images)
        st.success("Enrollment saved successfully.")
        with st.container(border=True):
            st.markdown("**Enrollment Summary**")
            st.write(f"Student: {enrollment['student_name']} ({enrollment['student_id']})")
            st.write(f"Reference images: {len(enrollment['reference_images'])}")
            st.write(f"Created at: {enrollment['created_at']}")
            st.caption(f"Saved under data/enrollment/{enrollment['student_id']}/")


if __name__ == "__main__":
    main()

