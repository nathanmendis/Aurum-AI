# 🤖 Agent Build Guide: AI Video KYC & Loan Onboarding

This document is a step-by-step execution manual for an AI Agent to build this project from scratch. Follow these steps sequentially to ensure 100% feature coverage including **LangGraph Orchestration**.

---

## 🛠️ Step 1: Foundation & Environment
1. **Initialize Project**: Use `fastapi` and `uvicorn`. Set up a Python 3.10+ environment strictly using **Poetry**.
2. **Install Dependencies**:
   - `langgraph`, `langchain-groq`, `pydantic` (Orchestration)
   - `fastapi`, `uvicorn`, `websockets` (Server)
   - `faster-whisper`, `ctranslate2` (ML)
   - `opencv-python`, `mediapipe`, `deepface` (CV)
   - `google-api-python-client` (Gmail)
3. **Project Tree**:
   ```
   app/
     api/            # Endpoints (Admin, User, WebSocket)
     graph/          # LangGraph Nodes and State definitions
     services/       # ML, CV logic
     core/           # Config, Security
     models/         # Pydantic schemas
   ```

---

## 🧠 Step 2: The Graph Engine (`graph/flow.py`)
1. **Define State**: Create a `TypedDict` or Pydantic model to track extracted fields and session status.
2. **Implement Nodes**:
   - **`extraction_node`**: Connects to **Groq/Llama-3** to pull features from transcripts.
   - **`question_node`**: Generates a follow-up if fields are missing.
   - **`kyc_node`**: High-level node that triggers CV services.
3. **Define Transitions**:
   - Use `add_conditional_edges` to move from `extraction` to `kyc` only when mandatory data is present.

---

## 🎙️ Step 3: Real-Time Audio & UX Service (`services/`)
1. **STT Service**:
   - Load `faster-whisper-base` in `int8` mode.
   - **VAD Filter**: Implement `silero-vad` or Whisper's internal VAD to discard non-speech frames.
   - **Streaming**: Return partial transcripts to the frontend to minimize "User Waiting" time.
2. **TTS & Filler Service**:
   - Integrate with **ElevenLabs API** or **Coqui TTS** for low-latency streaming audio.
   - Create a `filler_manager` that can inject phrases like "Let me check that..." while the Graph processes heavy CV nodes.

---

## 🏗️ Step 4: Backend Orchestration (`main.py`)
1. **Websocket Handler**: 
   - **Duplex Audio**: Send audio chunks to the server and receive speech responses back simultaneously.
   - **Graph-Triggered Fillers**: If a node (like `KYC_Scan`) takes >1s, immediately send a filler audio packet to keep the user engaged.
2. **Admin API**:
   - `POST /admin/users`: Save user, send Gmail invite.
   - `GET /admin/audit`: Fetch persisted Graph Checkpoints for session history.

---

## 💻 Step 5: Frontend Development (React)
1. **User Interface**:
   - WebRTC for Camera/Mic.
   - **Live Graph Sidebar**: Show the extraction progress as the LangGraph state updates.
2. **Admin Dashboard**:
   - Table view with "View Transcript" and "Trust Score Details".

---

## 🧪 Step 6: Logic & Score
- **Fuzzy Matching**: Levenshtein check between User Spoken Name and Aadhaar Name.
- **Trust Score**: Final weighted average calculated in the Graph's `Finalize` node.

---

## 🐳 Step 7: Deployment (Docker)
1. **Dockerfile**: Multi-stage build to handle heavy ML/CV dependencies and lock Poetry versions.
2. **Containerization**: Use `docker-compose` to link Backend and React Frontend.

---

## 🏁 Step 8: Final Demo Polish
- Add Framer Motion transitions.
- Verify Gmail links redirect to the correct graph session.
- Ensure "Redo ID" logic works if the CV node returns a failure.
