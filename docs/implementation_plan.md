# 🚀 Implementation Plan: Agentic AI Video KYC & Loan Onboarding

This plan is optimized for a **hackathon timeline**, focusing on the Core MVPs and the Admin control system.

---

## 📅 Phase 1: Foundation & Admin Base (Hours 0-4)
- [ ] **Backend Setup**: Initialize FastAPI with **Poetry**. Configure CORS.
- [ ] **Project Structure**: Create `app/services`, `app/api`, and `app/graph` folders.
- [ ] **Orchestration**: Install and initialize **LangGraph** State Definitions.
- [ ] **Admin Console (Draft)**:
    - [ ] Create a "Users" table in React.
    - [ ] Integrate **Gmail API** to send unique session links.
- [ ] **Initial UI**: Landing page for borrowers that expects a `session_id`.

## 🎙️ Phase 2: AI Video & Voice (Hours 4-10)
- [ ] **WebRTC**: Live camera/mic capture in React.
- [ ] **Audio Pipeline**: 
    - [ ] **VAD Integration**: Filter silence to save tokens and reduce lag.
    - [ ] `faster-whisper` streaming transcription.
- [ ] **LangGraph Nodes**:
    - [ ] `Extraction Node`: Groq/Llama-3 integration.
    - [ ] **Streaming TTS**: Initialize ElevenLabs/FastLocal TTS for sentence-by-sentence playback.

## 🪪 Phase 3: Triple-Layer KYC (Hours 10-16)
- [ ] **Layer 1 (Liveness)**: `MediaPipe` integration.
- [ ] **Layer 2 (Aadhaar)**: 
    - [ ] Snap ID feature.
    - [ ] OCR extraction (Name/DOB/ID#).
- [ ] **UX Optimization**:
    - [ ] **Filler Speech**: Implementing "Aha", "I see", and "Processing your ID..." transitions to mask CV latency.
- [ ] **Layer 4 (Handwritten Challenge)**: 
    - [ ] Generate 4-digit code in **Graph State**.
    - [ ] OCR logic to read handwriting.

## ⚖️ Phase 4: Decision Engine & Admin Audit (Hours 16-20)
- [ ] **Performance Benchmarking**: Ensure end-to-end response time is < 800ms.
- [ ] **Form Generation**: 
    - [ ] Create a "Final Loan Form" template.
    - [ ] Use the **LangGraph Final State** to auto-fill the form.
    - [ ] Implement "Download as PDF" feature for the borrower.
- [ ] **Persistence**: Ensure LangGraph Checkpoints are saved.
- [ ] **Admin Details**:
    - [ ] "Session Audit" view to show transcripts and saved recordings.
    - [ ] Decision logs (Why they were approved/rejected).

## ✨ Phase 5: Polish & Deployment (Hours 20-24)
- [ ] **Dockerization**: 
    - [ ] Create `Dockerfile` and `docker-compose.yml`.
    - [ ] Ensure all dependencies are locked via `poetry.lock`.
- [ ] **Animations**: Framer Motion for premium feel.
- [ ] **Docs**: Final check of the `technical_doc.md`.

---

## 🛠️ Tooling
- **Orchestration**: **LangGraph**, LangChain.
- **Backend**: FastAPI, Poetry, Docker, `faster-whisper`, `groq`, `opencv-python`.
- **Frontend**: React, Tailwind, `framer-motion`.
