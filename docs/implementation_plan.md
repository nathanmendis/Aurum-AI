# 🚀 Implementation Plan: Agentic AI Video KYC & Loan Onboarding

This plan is optimized for a **hackathon timeline**, focusing on the Core MVPs and the Admin control system.

---

## 📅 Phase 1: Foundation & Admin Base (Hours 0-4)
- [ ] **Backend Setup**: Initialize FastAPI with **Poetry**. Configure CORS.
- [ ] **Project Structure**: Create `app/services`, `app/api`, and `app/models`.
- [ ] **Admin Console (Draft)**:
    - [ ] Create a "Users" table in React.
    - [ ] Integrate **Gmail API** to send unique session links.
- [ ] **Initial UI**: Landing page for borrowers that expects a `session_id`.

## 🎙️ Phase 2: AI Video & Voice (Hours 4-10)
- [ ] **WebRTC**: Live camera/mic capture in React.
- [ ] **Audio Pipeline**: 
    - [ ] Real-time chunking (3s).
    - [ ] `faster-whisper` integration on Backend.
- [ ] **LLM Integration**:
    - [ ] Groq/Llama-3 for ultra-fast conversational extraction.
    - [ ] Live UI sync: Show transcript and extracted data updating as the user talks.

## 🪪 Phase 3: Triple-Layer KYC (Hours 10-16)
- [ ] **Layer 1 (Liveness)**: `MediaPipe` integration for blink/motion detection.
- [ ] **Layer 2 (Aadhaar)**: 
    - [ ] Snap ID feature.
    - [ ] OCR extraction (Name/DOB/ID#).
    - [ ] Face Match: Live vs Aadhaar Photo.
- [ ] **Layer 4 (Handwritten Challenge)**: 
    - [ ] Generate 4-digit code in Backend.
    - [ ] OCR logic to read handwriting from a captured frame.

## ⚖️ Phase 4: Decision Engine & Admin Audit (Hours 16-20)
- [ ] **Logic**: Final Trust Score calculation (Face + ID + Challenge).
- [ ] **Admin Details**:
    - [ ] "Session Audit" view to show transcripts and saved recordings.
    - [ ] Decision logs (Why they were approved/rejected).

## ✨ Phase 5: Polish & Deployment (Hours 20-24)
- [ ] **Dockerization**: 
    - [ ] Create `Dockerfile` and `docker-compose.yml`.
    - [ ] Ensure all dependencies are locked via `poetry.lock`.
- [ ] **Animations**: Framer Motion for premium feel.
- [ ] **Backup**: Record a "Golden Path" demo video.
- [ ] **Docs**: Final check of the `technical_doc.md`.

---

## 🛠️ Tooling
- **Backend**: FastAPI, Poetry, Docker, `faster-whisper`, `groq`, `opencv-python`.
- **Frontend**: React, Tailwind, `framer-motion`.
