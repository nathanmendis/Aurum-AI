# 🔀 Data Flow Diagram (LangGraph)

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

    Admin -- "User Data" --> Orchestrator[FastAPI]
    Orchestrator -- "Invite" --> Gmail
    
    subgraph LangGraph_Engine
        Audio --> STT[Whisper]
        STT --> Graph[Stateful Graph]
        Graph --> Extraction[Extraction Node]
        Graph --> CV[Vision Node]
        CV --> Audit[Audit/Score Node]
    end

    Frames --> CV
    ID --> CV
    
    Audit -- "Offer/Reject" --> User((User))
    Audit -- "Decision Logs" --> Admin
```

## Data Transformation Pipeline
1. **Admin Trigger**: `Details` $\rightarrow$ `Gmail Link` $\rightarrow$ `User Entry`.
2. **Audio Pipeline**: `Speech` $\rightarrow$ `Text` $\rightarrow$ `Graph Extraction Node` $\rightarrow$ `Persistent State`.
3. **Vision Pipeline**: `Face/Aadhaar Frame` $\rightarrow$ `Graph Vision Node` $\rightarrow$ `Similarity Score`.
4. **Challenge Pipeline**: `Handwritten Frame` $\rightarrow$ `Graph Security Node` $\rightarrow$ `Verification`.
5. **Final Output**: `Graph Audit Node` $\rightarrow$ `Final Loan Decision`.
