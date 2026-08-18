SAMPLE_STUDENT = {
    "student_id": "STU001",
    "student_name": "Amit Das",
    "course": "Computer Science",
    "exam": "Data Structures Midterm",
}

SAMPLE_EVENTS = [
    {
        "time": "02:15",
        "event": "Phone Detected",
        "severity": "Medium",
        "description": "A handheld device was visible near the lower edge of the frame.",
    },
    {
        "time": "04:12",
        "event": "Second Person Detected",
        "severity": "High",
        "description": "Another person briefly appeared in the background during the session.",
    },
    {
        "time": "07:30",
        "event": "Face Missing",
        "severity": "Low",
        "description": "The candidate's face was not visible for a short interval.",
    },
]

SAMPLE_SESSION = {
    "student_name": SAMPLE_STUDENT["student_name"],
    "student_id": SAMPLE_STUDENT["student_id"],
    "session_id": "SESSION-001",
    "status": "Pending Review",
    "risk_score": 65,
    "identity_confidence": 92,
    "duration": "45 min",
    "events": SAMPLE_EVENTS,
    "recommendation": (
        "Multiple observable events were flagged during the session. Review the associated "
        "evidence before making the final examination decision."
    ),
    "reviewer_decision": "Pending Review",
    "reviewer_notes": "Awaiting human review.",
}

RECENT_SESSIONS = [
    {
        "session_id": "SESSION-001",
        "student_name": "Amit Das",
        "student_id": "STU001",
        "status": "Pending Review",
        "risk_score": 65,
        "flagged_events": 3,
    },
    {
        "session_id": "SESSION-002",
        "student_name": "Priya Sharma",
        "student_id": "STU002",
        "status": "Cleared",
        "risk_score": 18,
        "flagged_events": 0,
    },
    {
        "session_id": "SESSION-003",
        "student_name": "Rahul Mehta",
        "student_id": "STU003",
        "status": "Escalated",
        "risk_score": 82,
        "flagged_events": 5,
    },
]

DASHBOARD_COUNTS = {
    "enrolled_students": 24,
    "recent_sessions": 12,
    "needs_review": 4,
    "high_risk": 2,
}

