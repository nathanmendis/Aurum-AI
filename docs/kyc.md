# 🪪 KYC Module: Verification & Trust

This module manages the triple-layer verification of identity: Live Face, Aadhaar Details, and the Handwritten Challenge.

---

### Workflow Diagram: Multi-Layer Verification Pipeline
```mermaid
graph TD
    A[Capture Live Face] --> B[Capture Aadhaar Card]
    B --> C[Extract Aadhaar Details via OCR]
    C --> D[Challenge Phase: Generate Random ID]
    D --> E[User Holds Page with handwritten ID]
    E --> F[OCR: Handwritten Number Recognition]
    F --> G{All Matches Pass?}
    G -- Yes --> H[Update Status: Verified ✅]
    G -- No --> I[Trigger Manual Review / Retry]
```

## 📄 1. Triple-Layer Logic

### Layer 1: Face Enrollment
- Capture a high-resolution frame of the user's face.
- Perform liveness checks (blinking/movement).
- This serves as the "Primary Identity" for the session.

### Layer 2: Aadhaar OCR
- **Input**: Image of Aadhaar Card.
- **Logic**: 
    - Extract Name, DOB, and Aadhaar Number.
    - Match face on Aadhaar card with Primary Identity (Layer 1).

### Layer 3: Handwritten Challenge (Liveness Level 2)
- **Objective**: Prevent video playback and deepfake attacks.
- **Implementation**:
    1. System displays a random 4-digit code (e.g., `8241`).
    2. User writes this on a blank paper and holds it up.
    3. CV Module uses OCR to read the handwritten digits.
    4. Match the read digits against the generated challenge.

---

## ✅ 2. Verification Engine
Once all layers are captured, the engine runs the following checks:

| Check | Requirement | Tolerance |
|-------|-------------|-----------|
| Face Match | Match Live vs Aadhaar | > 0.75 |
| PII Validation | Conversation vs Aadhaar | Fuzzy Match > 0.8 |
| **Challenge Match** | **OCR(Handwritten) == Challenge Code** | **Strict (100% Match)** |

---

## 🛡️ 3. Adjusted Trust Score Algorithm

| Factor | Weight | Penalty |
|--------|--------|---------|
| Handwritten Challenge | 40% | Rejection if failed |
| Face Match (Live vs ID)| 30% | -50 if < 0.7 |
| Aadhaar Data Validity | 30% | -30 if inconsistent |

---

## 🔄 Final Onboarding State Machine
1. **PENDING**: Started.
2. **FACE_ENROLL**: Live face captured.
3. **ID_CAPTURE**: Aadhaar image captured.
4. **CHALLENGE_PHASE**: Number displayed; waiting for paper capture.
5. **VERIFYING**: Running multi-stage OCR and Match.
6. **DECIDED**: Final offer.
