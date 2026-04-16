# 🪪 KYC Module: Verification & Trust

This module manages the triple-layer verification of identity: Live Face, Aadhaar Details, and the Handwritten Challenge, all controlled by a **LangGraph State Machine**.

---

### Workflow Diagram: LangGraph KYC Flow
```mermaid
graph TD
    A[Node: Face enrollment] --> B[Node: Aadhaar capture]
    B --> C[Node: OCR extraction]
    C --> D[Node: Challenge generation]
    D --> E[Node: Handwritten verification]
    
    E --> F{Verification Success?}
    F -- Yes --> G[Node: Decision offer]
    F -- No --> H[Node: Retry logic]
    H --> B
```

## 📄 1. Triple-Layer Logic

### Layer 1: Face Enrollment
- Capture a high-resolution frame of the user's face.
- Perform liveness checks (blinking/movement).
- **Graph State**: Updated with `face_enrolled: true`.

### Layer 2: Aadhaar OCR
- **Input**: Image of Aadhaar Card.
- **Logic**: 
    - Extract Name, DOB, and Aadhaar Number.
    - Match face on Aadhaar card with Primary Identity (Layer 1).
- **Graph State**: Updated with `id_verified: true`.

### Layer 3: Handwritten Challenge (Liveness Level 2)
- **Objective**: Prevent video playback and deepfake attacks.
- **Implementation**:
    1. System displays a random 4-digit code (e.g., `8241`).
    2. User writes this on a blank paper and holds it up.
    3. CV Module uses OCR to read the handwritten digits.
- **Graph State**: Updated with `challenge_passed: true`.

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
The **LangGraph Orchestrator** calculates the final score before transitioning to the `Offer` node.

| Factor | Weight | Penalty |
|--------|--------|---------|
| Handwritten Challenge | 40% | Rejection if failed |
| Face Match (Live vs ID)| 30% | -50 if < 0.7 |
| Aadhaar Data Validity | 30% | -30 if inconsistent |

---

## 🔄 LangGraph Onboarding State Machine
The entire session is a persistent graph with the following states:

1. **INTERVIEW**: LLM-led data collection.
2. **FACE_ENROLL**: Live face captured and checked for liveness.
3. **ID_CAPTURE**: Aadhaar image processing.
4. **CHALLENGE**: Handwritten verification phase.
5. **AUDIT**: Final verification engine execution.
6. **DECISION**: Final approval/rejection offer.
