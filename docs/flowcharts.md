# 🗺️ Flowcharts (LangGraph Optimized)

## 1. End-to-End User Journey

```mermaid
graph TD
    Start[Landing Page] --> Stream[Start Video Stream]
    Stream --> Greet[Node: AI Greeting]
    Greet --> Input[Node: Interview Extraction]
    Input --> KYC1[Node: Face Enrollment]
    KYC1 --> KYC2[Node: Aadhaar Capture]
    KYC2 --> KYC3[Node: Handwritten Challenge]
    
    subgraph LangGraph Security
        KYC3 --> Gen[State: Generate Code]
        Gen --> UserShow[User shows paper]
        UserShow --> OCR[OCR Validation Node]
    end

    OCR --> Audit[Node: Audit Score]
    Audit --> Form[Node: Generate Loan Form]
    Form --> Final[Final Loan Offer Screen]
```

## 2. Graph Decision Logic

```mermaid
flowchart TD
    A[Start Evaluation Node] --> B{Income > 30000?}
    B -- No --> C[Node: Reject Offer]
    B -- Yes --> D{Handwritten Match?}
    D -- No --> E[State: Loop to Retry]
    E --> KYC3[Handwritten Challenge]
    D -- Yes --> F{Face Match > 0.75?}
    F -- No --> G[Node: Admin Review]
    F -- Yes --> J[Node: Approve Offer]
```

## 3. LangGraph Orchestration Architecture
```mermaid
graph LR
    subgraph Frontend
        V[Video/Audio Stream]
    end

    subgraph LangGraph
        direction TB
        Node1[STT/Extraction]
        Node2[Face Liveness]
        Node3[OCR/KYC]
        Node4[Audit Engine]
    end

    V --> Node1
    Node1 --> Node2
    Node2 --> Node3
    Node3 --> Node4
    Node4 --> Offer[Final UI Update]
```
