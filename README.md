<<<<<<< HEAD
# Offline AI Proctoring

A Streamlit frontend for reviewing offline AI proctoring sessions.

This project currently contains the UI layer only. AI identity, verification, risk calculation, video processing, RAG, and graph workflows are intentionally left for backend modules.

## Run

```bash
streamlit run app/streamlit_app.py
```

=======
# Offline Proctoring — Identity Verification System

## 1. Project Overview

We are building an **offline identity-verification module for an online/offline proctoring system**.

The goal is not to build a complete examination platform. Instead, we simulate a candidate sitting for approximately **5 minutes**, record/process the session video, and determine whether the person observed during the session is consistent with the identity established during enrollment.

The project combines:

- ID-card information extraction
- ID-card face extraction
- User-entered information validation
- Video/frame processing
- Person and face detection
- Face-quality assessment
- Face embeddings
- Temporal/dynamic embedding aggregation
- Identity similarity and verification
- Presence/missing-person analysis
- LangGraph workflow orchestration
- RAG for policy/evidence explanation
- Streamlit frontend

### Core idea

```text
ID Card
   ↓
Identity Enrollment
   ↓
Reference Face Embedding
   ↓
5-Minute Exam Session
   ↓
Video
   ↓
Frame Sampling
   ↓
Person / Face Detection
   ↓
Face Quality Filtering
   ↓
Frame-Level Face Embeddings
   ↓
Temporal / Cumulative Embedding
   ↓
Compare With Reference Identity
   ↓
Presence + Identity + Temporal Analysis
   ↓
Verification Decision
   ↓
RAG-Based Policy Explanation
   ↓
Streamlit Report
```

---

# 2. What Problem Are We Solving?

In a proctored examination, we need to answer:

> **"Is the person appearing throughout the examination session consistent with the identity registered before the exam?"**

There are actually several separate questions:

### Question 1 — Does the ID card contain the claimed information?

We compare:

```text
User-entered information
          ↕
ID-card OCR information
```

### Question 2 — Is there a person in the examination video?

We analyze sampled frames:

```text
Frame → Person detected / Person missing
```

### Question 3 — Is the detected face the enrolled person?

We compare:

```text
ID-card/reference face embedding
          ↕
Video face embeddings
```

### Question 4 — Is the identity consistent over time?

We don't rely on one frame. We analyze the face embeddings across the complete session.

This is why our project uses **dynamic/temporal embeddings**.

---

# 3. Important Concept: Detection ≠ Verification

This distinction must be understood by everyone.

### Person detected

Means:

> A person appears to be present in the frame.

It does **not** mean that the person is the registered candidate.

### Face detected

Means:

> A face was located in the frame.

It does **not** automatically mean that the face belongs to the candidate.

### Identity verified

Means:

> The observed face embeddings provide sufficient evidence of similarity and temporal consistency with the enrolled identity.

Therefore:

```text
Person Detection
       ↓
Face Detection
       ↓
Face Embedding
       ↓
Identity Comparison
       ↓
Identity Verification
```

---

# 4. Complete System Workflow

## Stage 1 — Identity Enrollment

The candidate starts by providing:

- Identity card
- Name
- Student/user ID
- Other required information

The ID card goes through an OCR/document-processing pipeline.

```text
ID Card
   │
   ├──────────────→ OCR
   │                  │
   │                  ▼
   │            Name / ID / DOB
   │
   └──────────────→ Face Extraction
                      │
                      ▼
                 ID-card Face
                      │
                      ▼
               Face Embedding
```

The result is a reference identity record:

```python
identity_record = {
    "user_id": "...",
    "name": "...",
    "id_number": "...",
    "dob": "...",
    "face_embedding": [...],
    "data_match": True
}
```

---

# 5. Stage 2 — Validate User Information

The user-entered information is compared with the information extracted from the ID card.

Example:

```text
                 User Input       ID Card OCR

Name             Ashim            Ashim        ✓
ID               ABC123           ABC123       ✓
DOB              XX/XX/XXXX       XX/XX/XXXX   ✓
```

If the information differs:

```text
⚠ Information mismatch
```

This is **document/data validation**.

It is not yet biometric verification.

---

# 6. Stage 3 — 5-Minute Exam Simulation

We do not need to build a complete exam platform for this project.

The candidate simply sits for approximately five minutes.

```text
Candidate
    ↓
Camera / Video
    ↓
5-minute session
    ↓
Exam video
```

The frontend is responsible for providing the session experience and obtaining the video.

The backend is responsible for analyzing the resulting video.

---

# 7. Stage 4 — Video Processing

The video is not directly converted into one giant embedding.

Instead:

```text
Video
  ↓
Frame Sampling
  ↓
Individual Frames
```

For example:

```text
5 minutes × 3 FPS ≈ 900 frames
```

The sampling rate should be configurable.

We do not necessarily need to process every original video frame.

---

# 8. Stage 5 — Person Detection

Each sampled frame is analyzed.

```text
Frame
  ↓
Person Detection
  │
  ├── Person detected
  │
  └── Person missing
```

Example:

```text
Frame 001 → detected
Frame 002 → detected
Frame 003 → detected
Frame 004 → missing
Frame 005 → detected
```

This allows us to calculate:

```text
Total frames
Detected frames
Missing frames
Presence ratio
```

Example:

```text
Total frames:      900
Detected frames:   810
Missing frames:     90

Presence ratio = 810 / 900 = 90%
```

For our initial prototype, we will use the **50% presence requirement as a configurable project threshold**, not as a universal biometric rule.

---

# 9. Stage 6 — Face Detection

When a person is detected, we look for the face.

```text
Frame
  ↓
Face Detection
  ↓
Face Crop
  ↓
Face Alignment
```

We must handle:

```text
0 faces
1 face
2+ faces
```

Multiple faces should be preserved as an event/data point rather than automatically interpreted as cheating.

---

# 10. Stage 7 — Face Quality Assessment

Not every detected face is useful for recognition.

A frame may be:

- Blurry
- Too dark
- Overexposed
- Too small
- Extreme head pose
- Partially visible

Therefore each face receives quality information.

Conceptually:

```text
Frame
 ↓
Face
 ↓
Quality Assessment
 ├── Blur
 ├── Face size
 ├── Pose
 ├── Illumination
 └── Detection confidence
```

Example:

```text
Frame 382
Quality score: 0.94
```

Low-quality frames should be marked, not blindly deleted.

---

# 11. Stage 8 — Frame-Level Face Embeddings

For every usable face:

```text
Face
  ↓
Same embedding model used for enrollment
  ↓
Face embedding
```

For example:

```text
Frame 001 → E1
Frame 002 → E2
Frame 003 → E3
...
Frame 800 → E800
```

The embedding model and preprocessing **must be identical** between:

```text
ID-card/reference face
```

and

```text
Exam-video face
```

Otherwise the embeddings cannot be reliably compared.

---

# 12. Frame-Level Data Contract

The video pipeline should produce data similar to:

```python
{
    "frame_id": 123,
    "timestamp": 41.0,
    "person_detected": True,
    "face_detected": True,
    "face_count": 1,
    "face_bbox": [...],
    "quality_score": 0.94,
    "face_embedding": [...]
}
```

For a missing-person frame:

```python
{
    "frame_id": 124,
    "timestamp": 41.33,
    "person_detected": False,
    "face_detected": False,
    "face_count": 0,
    "face_bbox": None,
    "quality_score": 0.0,
    "face_embedding": None
}
```

This is the main handoff from the video pipeline to the verification engine.

---

# 13. Stage 9 — Dynamic / Temporal Embeddings

This is one of the important technical ideas of the project.

We don't only create one embedding for the entire video.

We have:

```text
E1
E2
E3
...
EN
```

These embeddings represent the candidate across time.

We can aggregate them into a cumulative representation.

### Basic approach

```text
E_video = mean(E1, E2, ..., EN)
```

### Better approach

Use quality-weighted aggregation:

```text
E_video =
Σ(E_i × Quality_i)
─────────────────
    Σ Quality_i
```

Then normalize the resulting embedding.

---

# 14. Temporal Windows

Instead of only creating one embedding for five minutes, divide the session into windows.

For example:

```text
00:00–00:30
00:30–01:00
01:00–01:30
01:30–02:00
...
```

For each window:

```text
Frame embeddings
      ↓
Quality filtering
      ↓
Embedding aggregation
      ↓
Window embedding
      ↓
Compare with reference embedding
```

Example:

```text
Window             Similarity

00:00–00:30          0.94
00:30–01:00          0.95
01:00–01:30          0.93
01:30–02:00          0.92
02:00–02:30          0.42  ← anomaly
02:30–03:00          0.94
```

This allows us to identify temporary identity anomalies.

---

# 15. Stage 10 — Identity Comparison

The reference embedding comes from the ID-card/enrollment process.

The video pipeline produces frame/window embeddings.

We compare:

```text
Reference ID embedding
          ↕
Video/window embedding
```

Using an appropriate embedding similarity measure such as cosine similarity.

Example:

```text
Reference ↔ Video Window

0.94 → strong similarity
0.95 → strong similarity
0.42 → potential mismatch
```

The exact decision threshold must eventually be **validated/calibrated using labeled test data**. We should not claim that one universal cosine-similarity value equals a particular probability of identity.

---

# 16. Stage 11 — Temporal Consistency

We need to know whether the identity remains consistent over the session.

Example:

```text
Window 1 → MATCH
Window 2 → MATCH
Window 3 → MATCH
Window 4 → MISMATCH
Window 5 → MATCH
```

This can produce:

```text
Temporal consistency: 0.91
```

The exact formula will be documented by the verification module.

---

# 17. Stage 12 — Decision Engine

The final decision should consider multiple signals:

```text
Presence ratio
       +
Valid face frames
       +
Face similarity
       +
Temporal consistency
       +
Identity anomalies
       ↓
Decision Engine
```

We should support at least three outcomes:

```text
VERIFIED
REVIEW
INSUFFICIENT_EVIDENCE
```

### VERIFIED

Sufficient evidence that the observed identity is consistent with the enrolled identity.

### REVIEW

An identity anomaly or unusual condition requires human review.

### INSUFFICIENT_EVIDENCE

There are not enough reliable observations to make a reasonable decision.

We should avoid treating every missing or low-quality frame as evidence of cheating.

---

# 18. Stage 13 — RAG Layer

RAG is **not responsible for recognizing the face**.

The biometric/vision system produces the facts:

```text
Identity mismatch detected
Timestamp: 02:14–02:27
Similarity: 0.42
```

The RAG system can then retrieve relevant policies:

```text
Proctoring Policy
Identity Verification Rules
Exam Guidelines
```

and help explain what the event means according to those policies.

Correct architecture:

```text
Vision / Verification
        ↓
Objective Events
        ↓
RAG Retrieval
        ↓
Relevant Policy
        ↓
LLM Explanation
```

Incorrect architecture:

```text
RAG / LLM
    ↓
"Does this face belong to the student?"
```

The LLM should explain evidence and policy, not replace the biometric verifier.

---

# 19. Stage 14 — Streamlit Frontend

The Streamlit application provides the user-facing experience.

Main flow:

```text
Identity Registration
        ↓
ID Card Upload
        ↓
Information Review
        ↓
Reference Face Confirmation
        ↓
5-Minute Session
        ↓
Video Processing
        ↓
Verification
        ↓
Results Dashboard
```

The results page should show information such as:

```text
Candidate: Ashim

Presence Ratio:        90.8%
Valid Face Frames:     817
Similarity Score:      0.93
Temporal Consistency:  0.95

Status:
✓ VERIFIED
```

If there is an anomaly:

```text
⚠ Identity anomaly detected

Timestamp:
02:14–02:27

Similarity:
0.42

Status:
REVIEW
```

Where available, relevant frames can also be displayed.

---

# 20. LangGraph Architecture

LangGraph will orchestrate the complete workflow.

A conceptual graph:

```text
START
  ↓
Extract ID Information
  ↓
Extract Reference Face
  ↓
Validate User Data
  ↓
Create Identity Record
  ↓
Start / Receive Exam Video
  ↓
Extract Frames
  ↓
Detect Person
  ↓
Detect Face
  ↓
Assess Quality
  ↓
Generate Face Embeddings
  ↓
Aggregate Temporal Embeddings
  ↓
Compare Identity
  ↓
Analyze Presence / Anomalies
  ↓
Decision Engine
  ↓
Retrieve Relevant Policy
  ↓
Generate Explanation
  ↓
Final Report
  ↓
END
```

LangGraph is the **orchestration layer**.

It should not replace the computer-vision algorithms.

---

# 21. Where LangChain Fits

LangChain is mainly useful for the RAG layer:

```text
Policy Documents
      ↓
Document Loading
      ↓
Chunking
      ↓
Embedding
      ↓
Vector Store
      ↓
Retriever
      ↓
Relevant Policy
      ↓
LLM
      ↓
Explanation
```

For the biometric pipeline, dedicated computer-vision libraries are more appropriate.

---

# 22. Team Responsibilities

We have four people.

## Person 1 — Shivam
### ID Card & Identity Enrollment

Shivam owns:

- ID-card upload/input processing
- OCR/document information extraction
- Name/ID/DOB extraction
- ID-card face extraction
- Face alignment/preprocessing
- Reference face embedding
- User-entered data vs OCR validation
- `identity_record` creation

Main output:

```python
identity_record = {
    "user_id": "...",
    "name": "...",
    "id_number": "...",
    "dob": "...",
    "face_embedding": [...],
    "data_match": True
}
```

Shivam does **not** own:

- Video processing
- Temporal embeddings
- Final verification
- Streamlit
- RAG

---

# 23. Person 2 — Ashim
### Video Processing & Face Embedding

Ashim owns:

- Video input
- Video metadata
- Configurable frame sampling
- Person detection
- Face detection
- Face cropping
- Face alignment
- Face-quality assessment
- Frame-level face embeddings
- Frame-level data structure
- Intermediate embedding/result storage
- Video pipeline testing

Main output:

```python
frame_data = {
    "frame_id": 123,
    "timestamp": 41.0,
    "person_detected": True,
    "face_detected": True,
    "face_count": 1,
    "face_bbox": [...],
    "quality_score": 0.94,
    "face_embedding": [...]
}
```

Ashim does **not** own:

- ID-card OCR
- Final identity decision
- Temporal verification logic
- Streamlit
- RAG

---

# 24. Person 3 — Amit
### Streamlit Frontend & User Experience

Amit owns:

- Streamlit application
- Enrollment UI
- ID-card upload interface
- User-information input
- Extracted-information display
- Reference-face display
- 5-minute exam-session interface
- Video upload/recording interface
- Processing/status UI
- Results dashboard
- Timeline/anomaly visualization
- Final report UI

Amit should initially use **mock data** so development does not depend on the backend being complete.

Amit does **not** own:

- OCR implementation
- Face recognition
- Embedding generation
- Verification algorithms
- RAG logic

---

# 25. Person 4 — Abhijit
### Verification, Temporal Embeddings & Decision Engine

Abhijit owns:

- Mock test-data generation
- Presence/missing-person analysis
- Face-quality filtering
- Frame-level similarity
- Cumulative embedding
- Quality-weighted embedding aggregation
- Temporal windows
- Temporal consistency
- Identity anomaly detection
- Verification decision engine
- Verification result schema
- Unit testing

Main output:

```python
verification_result = {
    "status": "VERIFIED",

    "presence": {
        "total_frames": 900,
        "detected_frames": 810,
        "missing_frames": 90,
        "presence_ratio": 0.90
    },

    "identity": {
        "mean_similarity": 0.93,
        "temporal_consistency": 0.95
    },

    "windows": [],
    "anomalies": [],
    "valid_embeddings": 780
}
```

Abhijit does **not** own:

- ID-card OCR
- Video extraction
- Streamlit
- Final RAG implementation

---

# 26. How We Work Simultaneously

The biggest rule:

> **Nobody should wait for another person's code to be finished.**

We define interfaces first and use mock data.

### Shivam

Uses:

```text
Mock user information
Mock/test ID cards
```

until the rest of the system is ready.

### Ashim

Uses:

```text
Mock/test videos
```

and produces frame-level structures.

### Amit

Uses:

```text
Mock identity_record
Mock verification_result
```

to build the complete UI.

### Abhijit

Uses:

```text
Mock 512-dimensional embeddings
Mock frame metadata
```

to build and test the verification engine.

Then integration simply replaces:

```text
MOCK INPUT
```

with:

```text
REAL MODULE OUTPUT
```

---

# 27. Shared Data Contracts

Everyone must agree on the data structures before implementation.

### Identity Record

```python
identity_record = {
    "user_id": str,
    "name": str,
    "id_number": str,
    "dob": str,
    "face_embedding": list,
    "data_match": bool
}
```

### Frame Record

```python
frame_data = {
    "frame_id": int,
    "timestamp": float,
    "person_detected": bool,
    "face_detected": bool,
    "face_count": int,
    "face_bbox": list | None,
    "quality_score": float,
    "face_embedding": list | None
}
```

### Verification Result

```python
verification_result = {
    "status": str,
    "presence": {},
    "identity": {},
    "windows": [],
    "anomalies": [],
    "valid_embeddings": int
}
```

These contracts should remain stable during integration.

---

# 28. Mock Data Strategy

Mock data is a critical part of parallel development.

## Normal Scenario

```text
~90% person presence
High-quality faces
High identity similarity
No major anomalies

Expected:
VERIFIED
```

## Identity Anomaly Scenario

```text
~90% presence
Mostly high similarity
One or more temporal windows with low similarity

Expected:
REVIEW
```

## Insufficient Evidence Scenario

```text
~30% presence
Many missing frames
Few valid face embeddings

Expected:
INSUFFICIENT_EVIDENCE
```

This allows the frontend and verification engine to be developed before real video integration.

---

# 29. Repository Structure

A suggested structure:

```text
offline-proctoring/
│
├── app/
│   ├── streamlit_app.py
│   ├── pages/
│   │   ├── enrollment.py
│   │   ├── exam_session.py
│   │   └── results.py
│   └── components/
│
├── src/
│   ├── identity/
│   │   ├── id_card.py
│   │   ├── face_extraction.py
│   │   └── enrollment.py
│   │
│   ├── video/
│   │   ├── loader.py
│   │   ├── sampler.py
│   │   ├── person_detection.py
│   │   ├── face_detection.py
│   │   ├── quality.py
│   │   └── embedding.py
│   │
│   ├── verification/
│   │   ├── aggregation.py
│   │   ├── similarity.py
│   │   ├── presence.py
│   │   ├── temporal.py
│   │   └── decision.py
│   │
│   ├── rag/
│   │   ├── ingestion.py
│   │   ├── retrieval.py
│   │   └── explanation.py
│   │
│   ├── graph/
│   │   ├── state.py
│   │   ├── nodes.py
│   │   └── workflow.py
│   │
│   └── schemas.py
│
├── data/
│   ├── enrollment/
│   ├── videos/
│   ├── frames/
│   └── policies/
│
├── tests/
│
├── notebooks/
│
└── README.md
```

---

# 30. Recommended Development Order

Even though everyone works simultaneously, the overall project should progress in this order:

### Phase 1 — Parallel Development

**Shivam**
```text
ID card → OCR → face → reference embedding
```

**Ashim**
```text
Video → frames → person → face → embeddings
```

**Amit**
```text
Streamlit UI using mock data
```

**Abhijit**
```text
Mock embeddings → aggregation → similarity → temporal analysis → decision
```

### Phase 2 — First Integration

Connect:

```text
Shivam
   ↓
identity_record
   ↓
Abhijit
```

and:

```text
Ashim
   ↓
frame_data
   ↓
Abhijit
```

### Phase 3 — Frontend Integration

Connect:

```text
Shivam + Ashim + Abhijit
             ↓
           Amit
             ↓
         Streamlit
```

### Phase 4 — LangGraph

Once the individual components work:

```text
All backend components
        ↓
     LangGraph
        ↓
Unified workflow
```

### Phase 5 — RAG

Finally add:

```text
Proctoring policies
        ↓
Vector store
        ↓
Retriever
        ↓
LLM explanation
```

---

# 31. Important Technical Rules

### Rule 1 — Same embedding model

Shivam and Ashim must use the same face-embedding model and preprocessing.

```text
ID Face ──────→ Embedding Model ─────→ Reference Embedding
Video Face ───→ SAME Model ──────────→ Video Embedding
```

### Rule 2 — Don't call similarity a probability

If the model gives:

```text
cosine similarity = 0.93
```

display:

```text
Similarity Score: 0.93
```

Do not automatically call it:

```text
93% confidence
```

unless we calibrate that score properly.

### Rule 3 — Don't use one arbitrary threshold as scientific truth

The 50% presence value is our **initial prototype threshold** and must remain configurable.

Identity thresholds should be validated using test data.

### Rule 4 — Missing does not automatically mean cheating

A missing face can happen because of:

- Camera issue
- Lighting
- Head movement
- Temporary obstruction
- Network/video problems

Therefore:

```text
Missing
    ↓
Evidence / Event
```

not:

```text
Missing
    ↓
Cheating
```

### Rule 5 — RAG does not perform biometric verification

RAG explains events using policy documents.

The biometric pipeline performs identity verification.

---

# 32. Final Demo

The final demonstration should look like:

```text
                    START
                      │
                      ▼
             Upload Identity Card
                      │
                      ▼
              Enter User Details
                      │
                      ▼
              OCR + Face Extraction
                      │
                      ▼
               Data Validation
                      │
                      ▼
              Reference Identity
                      │
                      ▼
             Start 5-Minute Session
                      │
                      ▼
                 Record Video
                      │
                      ▼
                Extract Frames
                      │
                      ▼
              Detect Person / Face
                      │
                      ▼
               Quality Assessment
                      │
                      ▼
              Face Embeddings
                      │
                      ▼
             Temporal Aggregation
                      │
                      ▼
             Identity Comparison
                      │
                      ▼
              Presence Analysis
                      │
                      ▼
             Anomaly Detection
                      │
                      ▼
              Decision Engine
                      │
                      ▼
                  RAG Policy
                  Explanation
                      │
                      ▼
              Streamlit Dashboard
                      │
                      ▼
              FINAL VERIFICATION
```

---

# 33. What Success Looks Like

A successful MVP should be able to demonstrate all of the following:

- A user can provide an ID card.
- The system extracts structured identity information.
- The system extracts a reference face.
- The user's entered information is checked against the document.
- A 5-minute video/session can be processed.
- The video is sampled into frames.
- The system identifies whether a person/face is present.
- Face quality is considered.
- Face embeddings are generated.
- Frame-level embeddings are retained.
- Embeddings are aggregated temporally.
- The video identity is compared with the enrolled identity.
- Presence ratio is calculated.
- Temporal identity anomalies can be detected.
- The system produces `VERIFIED`, `REVIEW`, or `INSUFFICIENT_EVIDENCE`.
- Streamlit presents the complete workflow.
- RAG can explain relevant events using proctoring policy.
- LangGraph orchestrates the complete backend workflow.

---

# 34. One-Sentence Project Definition

> **We are building an offline, multi-stage identity-verification system for proctored examinations that establishes a candidate's identity from an ID document, analyzes their presence and face embeddings throughout a short examination video, performs temporal identity verification, and uses policy-aware RAG to explain verification events through a Streamlit interface.**

---

# 35. Team Ownership Summary

| Person | Name | Primary Responsibility | Main Output |
|---|---|---|---|
| 1 | **Shivam** | ID Card & Enrollment | `identity_record` |
| 2 | **Ashim** | Video & Face Embeddings | `frame_data` |
| 3 | **Amit** | Streamlit Frontend | UI / Dashboard |
| 4 | **Abhijit** | Verification & Temporal Analysis | `verification_result` |

## The four outputs connect like this:

```text
Shivam
identity_record
      │
      ├─────────────────┐
      │                 │
      ▼                 ▼
                    Abhijit
Ashim                 │
frame_data ───────────┤
                      │
                      ▼
             verification_result
                      │
                      ▼
                    Amit
                      │
                      ▼
                 Streamlit
```

The project should be developed as **four independent modules with clearly defined interfaces**, followed by integration through LangGraph and the final Streamlit application.
>>>>>>> upstream/master
