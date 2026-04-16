# 🔀 Data Flow Diagram (Updated)

## Level 1: System Process Flow

```mermaid
graph TD
    subgraph External
        Admin((Admin))
        Gmail[Gmail API]
    end

    subgraph Data_Inputs
        Audio[Live Speech]
        Frames[Video Frames]
        ID[Aadhaar Image]
    end

    Admin -- "User Data" --> Orchestrator[FastAPI Orchestrator]
    Orchestrator -- "Invite Payload" --> Gmail
    
    Audio -- "PCM Stream" --> STT[Whisper Engine]
    STT -- "Text String" --> LLM[Llama-3 Reasoning]
    
    Frames -- "Liveness" --> CV[Vision Module]
    ID -- "OCR/Match" --> CV
    
    LLM -- "Extracted Data" --> DB[(Session State)]
    CV -- "KYC Scores" --> DB
    
    DB -- "Aggregated Profile" --> Decision[Rule Engine]
    Decision -- "Transcripts/Offer" --> Admin
    Decision -- "Offer" --> User((User))
```

## Data Transformation Pipeline
1. **Admin Trigger**: `Details` $\rightarrow$ `Gmail Link` $\rightarrow$ `User Entry`.
2. **Audio Pipeline**: `Speech` $\rightarrow$ `Text` $\rightarrow$ `LLM Extraction` $\rightarrow$ `JSON Data`.
3. **Vision Pipeline**: `Face Frame` + `Aadhaar Frame` $\rightarrow$ `Similarity Score`.
4. **Challenge Pipeline**: `Handwritten Frame` $\rightarrow$ `Digits` vs `Challenge Code`.
5. **Final Output**: `(ML Data + CV Scores)` $\rightarrow$ `Loan Decision`.
