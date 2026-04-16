# 🧠 ML Module: NLP & Speech Intelligence

This module handles the core "Brain" of the system: Speech-to-Text (STT) and Large Language Model (LLM) reasoning, orchestrated by **LangGraph** with a focus on **Ultra-Low Latency**.

---

## 🎙️ Speech-to-Text: Faster-Whisper
**Objective**: Convert streaming audio chunks into high-accuracy text with <300ms latency.

### ⚡ Latency Optimization Strategy
To achieve a "real-time call feel," we implement the following:
1. **VAD (Voice Activity Detection)**: Processes audio only when speech is detected, preventing the LLM from processing silence.
2. **Streaming Transcriptions**: Provide interim results to the UI so the borrower sees their words appear instantly.
3. **Groq + Llama-3-70B**: Utilizing Groq LPU technology for <500ms Token-to-Speech latency.
4. **Streaming TTS**: The system starts speaking the first sentence of the response while the rest of the text is still being generated.

### Workflow Diagram: LangGraph Orchestration
```mermaid
graph TD
    A[User Speaks] --> B[Audio Packet Layer]
    B --> C{VAD Logic}
    C -- Speech --> D[Faster-Whisper STT]
    D --> E[Text Buffer]
    E --> F[LangGraph Orchestrator]
    
    subgraph LangGraph Nodes
    F --> G[Extraction Node]
    G --> H{Complete?}
    H -- No --> I[Question Node]
    H -- Yes --> J[KYC Transition]
    end

    I --> K[Streaming TTS Output]
    K --> L[Fillers/Thinking Speech]
```

### Implementation Logic:
1. **Audio Chunking**: Receive 16kHz mono audio via WebSocket or chunked POST.
2. **Language Detection**: Set `language=None` in `model.transcribe()` for EN/HI/MR support.
3. **VAD (Voice Activity Detection)**: Use Whisper's internal VAD to ignore silence.
4. **Transcribe**:
   - Model: `base`
   - Compute: `int8` (CPU optimized)
5. **Post-Processing**: Normalize text before sending to the Graph.

---

## 🧠 LLM Engine: LangGraph + Llama-3
**Objective**: Instead of a simple loop, use **LangGraph** to manage the state machine of the conversation.

### Why LangGraph?
- **State Management**: Persists the "Loan Application State" across turns automatically.
- **Conditional Logic**: Rules for when to move from "Interview" to "KYC".
- **Redo Loops**: If the CV module fails (blurry ID), the graph cycles back to the "Ask for ID" node.

### Implementation Logic:
- **State Schema**: A Pydantic model defining `name`, `income`, `employment_status`, and `current_step`.
- **System Prompt**: Defines the "Loan Officer" persona.
- **Nodes**:
    - `extract`: Uses LLM to find info in transcript.
    - `form_check`: Logic to see if we have enough info to move to KYC.
    - `ask_question`: Generates the next follow-up.

### Example LangGraph State:
```json
{
  "borrower_data": {
    "name": "Nathan",
    "income": null,
    "employment": "Software Engineer"
  },
  "current_node": "extract",
  "history": [...]
}
```

### Extraction Workflow:
1. **Input**: User transcript $\rightarrow$ `Extraction Node`.
2. **Process**: LLM updates the state (e.g., adds `income`).
3. **Transition**: `Conditional Edge` checks if all mandatory fields are filled.
4. **Output**: If incomplete, trigger `Question Node`. If complete, transition the entire system to `KYC Node`.
