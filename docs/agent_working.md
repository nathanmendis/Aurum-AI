# 🤖 Agent Build Guide: AI Video KYC & Loan Onboarding

This document is a step-by-step execution manual for an AI Agent to build this project from scratch. Follow these steps sequentially to ensure 100% feature coverage.

---

## 🛠️ Step 1: Foundation & Environment
1. **Initialize Project**: Use `fastapi` and `uvicorn`. Set up a Python 3.10+ environment strictly using **Poetry**.
2. **Install Dependencies**:
   - `fastapi`, `uvicorn`, `websockets`, `pydantic`
   - `faster-whisper`, `ctranslate2`, `transformers` (ML)
   - `opencv-python`, `mediapipe`, `deepface` (CV)
   - `google-api-python-client`, `google-auth-oauthlib` (Gmail)
   - `python-multipart`, `aiofiles` (Storage)
3. **Project Tree**:
   ```
   app/
     api/            # Endpoints (Admin, User, WebSocket)
     services/       # ML, CV, KYC, Email logic
     core/           # Config, Security
     models/         # Pydantic schemas
     static/         # Recordings/Snapshots
   ```

---

## 🎙️ Step 2: The ML Engine (`ml_service.py`)
1. **STT Implementation**:
   - Load `faster-whisper-base` in `int8` mode.
   - Implement `transcribe_stream` to handle 2-3s audio chunks.
   - Ensure `language=None` for auto-detection (EN/HI/MR).
2. **LLM Agent**:
   - Connect to **Groq/Llama-3** via API.
   - Create a `System Prompt` that forces JSON extraction for `name`, `income`, `employment`.
   - Implement **Stateful Memory**: Send the previous extraction results back to the LLM so it knows what to ask next.

---

## 👁️ Step 3: The CV & KYC Engine (`cv_service.py` & `kyc_service.py`)
1. **Liveness Check**:
   - Use `MediaPipe Face Mesh` to detect blinking and horizontal head movement.
2. **Face Match**:
   - Implement a function `compare_faces(live_frame, id_frame)` using `DeepFace`.
3. **Handwritten Challenge**:
   - Generate a random 4-digit code.
   - Use `OpenCV` to detect the paper and `Tesseract` to read digits.
4. **Aadhaar OCR**:
   - Extract Name and DOB from the captured ID image using Tesseract + Regex.

---

## 🏗️ Step 4: Backend Orchestration (`main.py`)
1. **Websocket Handler**: Manage the audio stream and pump transcript/data-updates to the React UI.
2. **Admin API**:
   - `POST /admin/users`: Save user, generate session link, and **Send Gmail** using `google-api-python-client`.
   - `GET /admin/audit`: Fetch session history and transcripts.

---

## 💻 Step 5: Frontend Development (React)
1. **User Interface**:
   - Use `navigator.mediaDevices.getUserMedia` for Video/Audio.
   - Implement **WebSocket-based UI updates**: Sidebar should highlight fields as they are returned from the Backend.
   - High-fidelity **Offer Screen** with confetti.
2. **Admin Dashboard**:
   - Table view for user list.
   - **Transcript Viewer**: Displays the timestamped conversation from the database.

---

## 🧪 Step 6: Integration & Logic Checks
- **Fuzzy Matching**: Implement Levenshtein distance check between User Spoken Name and Aadhaar Name.
- **Trust Score Calculation**: Final weighted average of Liveness, Face Match, OCR Match, and Challenge Success.
- **Error Handling**: Catch `cublas64_12.dll` errors by forcing `device="cpu"` if CUDA fails.

---

## 🐳 Step 7: Deployment (Docker)
1. **Dockerfile**: Create a multi-stage Dockerfile to minimize image size and lock down dependencies with `poetry.lock`.
2. **Containerization**: Use `docker-compose` to orchestrate the FastAPI backend, React frontend, and any necessary volumes for saved media.

---

## 🏁 Step 8: Final Demo Polish
- Add Framer Motion transitions to the UI.
- Ensure the "Congratulations" screen triggers when `eligible=True`.
- Verify the Gmail link actually redirects to the correct `session_id`.
