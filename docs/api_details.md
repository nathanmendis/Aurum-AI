# 🔌 API Details & Documentation (Updated)

The Backend is built with **FastAPI** using an asynchronous architecture. This version includes Admin management and Triple-Layer KYC support.

---

## 🛠️ Admin Management Endpoints

### 1. `POST /api/v1/admin/users`
Creates a new user and sends an onboarding link via Gmail.
- **Payload**: `{ "name": "Nathan", "email": "nathan@example.com", "phone": "9876543210" }`
- **Action**: Generates a unique `session_id` and triggers the Gmail API service.

### 2. `GET /api/v1/admin/users`
Lists all potential and active borrowers.
- **Response**: Array of `UserBase` objects with statuses (Invited, Ongoing, Completed).

### 3. `GET /api/v1/admin/sessions/{session_id}`
Detailed audit for a specific call.
- **Response**:
  ```json
  {
    "transcript": [ {"time": "12s", "speaker": "AI", "text": "..."}, ... ],
    "video_storage_path": "s3://bucket/video_001.mp4",
    "extracted_data": { "income": 45000, "job": "Dev" },
    "kyc_verification": {
        "face_match_score": 0.89,
        "challenge_code_verified": true,
        "id_ocr_name": "Nathan"
    }
  }
  ```

---

## 🧭 Onboarding Flow Endpoints

### 4. `POST /api/v1/onboarding/start`
Starts the video session (Client-side).
- **Request**: `{ "session_id": "uuid-v4" }` (from the link)
- **Response**: Initial WebSocket handshake details.

### 5. `WS /api/v1/onboarding/stream/{session_id}`
Handled in `ml_service.py`. Pumps audio chunks and receives real-time UI updates.

### 6. `POST /api/v1/onboarding/kyc/id-upload`
Uploads Aadhaar card for OCR processing.

### 7. `POST /api/v1/onboarding/kyc/challenge-verify`
Verifies the handwritten 4-digit code.
- **Payload**: `{"image": "base64_encoded_frame", "expected_code": "4921"}`
- **Response**: `{"verified": true, "confidence": 0.98}`

---

## 🗄️ Enhanced Data Models

```python
class UserProfile(BaseModel):
    user_id: str
    name: str
    email: str
    status: str  # PENDING, IN_PROGRESS, APPROVED, REJECTED
    trust_score: float = 0.0

class SessionAudit(BaseModel):
    session_id: str
    transcript: List[Dict[str, str]]
    video_url: str
    kyc_results: Dict[str, Any]
    final_decision: str
```

## 🔒 Security & Admin Auth
- **JWT Authentication**: Admin endpoints require a Bearer token.
- **Session Locking**: A `session_id` becomes invalid once the final decision is made to prevent replay attacks.
