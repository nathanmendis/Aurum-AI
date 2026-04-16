# 🗺️ Flowcharts

## 1. End-to-End User Journey (Updated)

```mermaid
graph TD
    Start[Landing Page] --> Stream[Start Video Stream]
    Stream --> Greet[AI Greets User]
    Greet --> Input[Interview: Income/Job]
    Input --> KYC1[Layer 1: Face Enrollment]
    KYC1 --> KYC2[Layer 2: Aadhaar Card Capture]
    KYC2 --> KYC3[Layer 3: Handwritten Challenge]
    
    subgraph Challenge Step
        KYC3 --> Gen[System Generates Random Code]
        Gen --> UserShow[User shows code on paper]
        UserShow --> OCR[OCR Validation]
    end

    OCR --> Decision[Run Decision Engine]
    Decision --> Final[Final Loan Offer Screen]
```

## 2. Decision Logic Flow

```mermaid
flowchart TD
    A[Start Evaluation] --> B{Income > 30000?}
    B -- No --> C[Reject: Low Income]
    B -- Yes --> D{Handwritten Code Match?}
    D -- No --> E[Reject: Fraud Verification Failed]
    D -- Yes --> F{Face Match > 0.75?}
    F -- No --> G[Flag: Manual Review]
    F -- Yes --> J[Approve: Generate Offer]
```

## 3. Triple-Layer Security Architecture
```mermaid
graph LR
    subgraph Security
        F[Face Liveness]
        I[ID Validation]
        H[Handwritten Challenge]
    end
    F & I & H --> Engine[Decision Intelligence]
    Engine --> Final[Offer]
```
