# 🧠 ML Module: NLP & Speech Intelligence

This module handles the core "Brain" of the system: Speech-to-Text (STT) and Large Language Model (LLM) reasoning.

---

## 🎙️ Speech-to-Text: Faster-Whisper
**Objective**: Convert streaming audio chunks into high-accuracy text with minimal latency.

### Workflow Diagram: Speech-to-Extraction Loop
```mermaid
graph TD
    A[User Speaks] --> B[Audio Packet Layer]
    B --> C{Voice Detected?}
    C -- No --> B
    C -- Yes --> D[Faster-Whisper STT]
    D --> E[Text Context Buffer]
    E --> F[Llama-3 Agent]
    F --> G{All Info Found?}
    G -- No --> H[Generate Follow-up Question]
    G -- Yes --> I[Trigger KYC Step]
    H --> J[TTS: Speak Question]
```

### Implementation Logic:
1. **Audio Chunking**: Receive 16kHz mono audio via WebSocket or chunked POST.
2. **Language Detection**: Set `language=None` in `model.transcribe()` to allow automatic detection. Supports 99+ languages including **English (en), Hindi (hi), and Marathi (mr)**.
3. **VAD (Voice Activity Detection)**: Use Whisper's internal VAD to ignore silence and only process actual speech.
4. **Transcribe**:
   - Model: `base`
   - Compute: `int8`
   - Device: `cpu`
5. **Post-Processing**: Normalize text before sending to LLM.

### Workflow:
`Audio Stream` $\rightarrow$ `Buffer (2.5s)` $\rightarrow$ `VAD Filter` $\rightarrow$ `Whisper Inference` $\rightarrow$ `Text Fragment` $\rightarrow$ `LLM Context`.

---

## 🧠 LLM Engine: Llama-3 (Agentic Extraction)
**Objective**: Understand intent, extract structured loan data, and manage the conversation flow.

### Implementation Logic:
- **System Prompt**: Defines the "Loan Officer" persona and the required data schema.
- **State Integration**: The LLM receives the *current state* of extracted data in every prompt to avoid asking redundant questions.
- **JSON Mode**: Forced output format for data extraction.

### Example System Prompt:
```text
You are an AI Loan Officer. Extract the following fields: [name, income, employment]. 
If a field is mentioned, return it in JSON: {"income": 50000}.
If a field is missing, ask a polite follow-up. 
Always stay professional and supportive.
```

### Extraction Workflow:
1. **Input**: User transcript + `{"name": "Nathan", "income": null}`.
2. **Analysis**: LLM detects "I work at Google as a dev".
3. **Action**: Extract `{"employment": "Google Dev"}` and generate the next response: "Great, and what is your monthly income?".
4. **Output**: Return a JSON object containing both the `data_delta` and the `speech_response`.
