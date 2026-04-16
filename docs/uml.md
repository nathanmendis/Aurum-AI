# 🏗️ UML Diagrams (Updated)

## 1. Sequence Diagram: Triple-Layer Onboarding & Admin Flow

```mermaid
sequenceDiagram
    participant A as Admin Dashboard
    participant G as Gmail API
    participant U as User (React)
    participant B as Backend (FastAPI)
    participant AI as AI Services (STT/LLM)
    participant CV as Computer Vision

    A->>B: Create User & Send Link
    B->>G: Trigger Invitation Email
    G-->>U: Receives Link
    
    U->>B: Start Session (Websocket)
    U->>AI: Stream Audio
    AI-->>U: Live Transcript & Data Sync
    
    Note over U,CV: KYC Triple-Layer
    U->>CV: Face Enrollment (Liveness)
    U->>CV: Aadhaar OCR & Face Match
    B->>U: Challenge: Write "8241"
    U->>CV: Capture Handwritten Page
    CV-->>B: Challenge Match Result
    
    B->>U: Final Loan Offer
    B->>A: Session Ready for Audit
```

## 2. Component Architecture (With Admin Layer)

```mermaid
graph TD
    subgraph Frontend
        Admin[Admin Dashboard]
        User[Borrower Interface]
    end

    subgraph API_Layer
        API[FastAPI Orchestrator]
    end

    subgraph Service_Layer
        STT[Whisper Service]
        LLM[Llama-3 Service]
        CV[CV & OCR Service]
        Email[Gmail API Service]
    end

    User --> API
    Admin --> API
    API --> STT
    API --> LLM
    API --> CV
    API --> Email
```
