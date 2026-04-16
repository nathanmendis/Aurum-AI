# 📄 Technical Design Document: Agentic AI Video KYC & Loan Onboarding

## 🏗️ Project Overview

This project is an end-to-end, AI-driven loan origination system that replaces traditional forms with a live, interactive video conversation. It leverages **LangGraph** for multi-agent state orchestration, alongside Speech-to-Text (STT), Large Language Models (LLM), and Computer Vision (CV) to automate data capture and KYC verification.

---

## 📜 1. Problem Statement
*(As provided in the Problem Statement 3 description)*
The system solves digital loan origination challenges (drop-offs, fraud, operational overhead) by providing a secure, intelligent interact channel for real-time onboarding and instant matching.

---

## 🗺️ 2. Project Documentation Index

| Document | Description |
|----------|-------------|
| [🚀 Implementation Plan](./docs/implementation_plan.md) | Phased roadmap focusing on **LangGraph**, Poetry & Docker. |
| [🏗️ UML Diagrams](./docs/uml.md) | Sequence and Class diagrams of the architecture. |
| [🔀 Data Flow Diagrams](./docs/dfd.md) | How data flows through the Graph from Audio to Offer. |
| [🔌 API Details](./docs/api_details.md) | FastAPI endpoints and WebSocket schemas. |
| [🧠 ML Module](./docs/ml.md) | STT logic + **LangGraph Orchestration** nodes. |
| [👁️ CV Module](./docs/cv.md) | Vision, Liveness, and Handwritten Digit OCR logic. |
| [🪪 KYC Module](./docs/kyc.md) | Aadhaar validation and the **Graph State Machine**. |
| [🗺️ Flowcharts](./docs/flowcharts.md) | Visual User Journey and Decision Engine logic. |
| [🏆 Selling Points](./docs/selling_points.md) | The "Winning Pitch" for judges and investors. |
| [🌐 Web Components](./docs/web.md) | UI/UX details and Admin Dashboard features. |
| [🤖 Agent Build Guide](./docs/agent_working.md) | Step-by-step manual for **LangGraph** execution. |
| [🚀 Bonus Features](./docs/bonus_features.md) | Vernacular support, Duress detection, and more. |

---

## 🧠 3. Verification: Scalability & Practicality Analysis

### **✅ Is it Scalable?**
- **Orchestration**: Built on **LangGraph**, allowing for complex, cyclical multi-agent workflows.
- **Infrastructure**: Built on **FastAPI (Asynchronous)** for high concurrency.
- **Environment**: All dependencies are locked via **Poetry** for reproducible builds.
- **Deployment**: Full **Dockerization** support for seamless cloud deployment (AWS/Azure/GCP).

### **✅ Is it Practical?**
- **Triple-Layer Security**: The **Handwritten Challenge** is a real-world defense against deepfake spoofing.
- **Edge-Case Handling**: Pre-processing for ID cards handles varied user environments.

### **🔥 The "WOW" Factor**
- **Zero-Form Experience**: User talks, form "auto-fills" live.
- **Ultra-Low Latency**: <500ms response time using **Groq** and **Streaming TTS**.
- **Human-Like Interaction**: The AI uses **Filler Speech** ("Uh-huh", "Let me check...") to mask background processing times, making it feel like a live human call.
- **Interactive Security**: The AI directs the user to write codes and show ID card details.

---

## 🔄 4. Key Functional Flow
1. **Entry**: Admin sends link via Gmail API $\rightarrow$ User entry.
2. **Interview**: **LangGraph** Extraction Node pulls data from audio.
3. **Verification**: 
    - Liveness check + Face Match.
    - Aadhaar OCR extraction.
    - **Handwritten Challenge** (Managed by the Graph's Security Node).
4. **Decisioning**: Trust score determines the offer (Audit Node).
5. **Form Generation**: Auto-fill a formal loan application using extracted data + transcript.
6. **Offer**: Instant approval display on React UI with "Download Form" button.

---

## 🏁 5. Judging Criteria Target
- **Digitization**: 100% Paperless with minimal manual input.
- **Accuracy**: Triple-Layer verification ensures >95% fraud detection.
- **Reliability**: Locked dependencies via Poetry and Containerized via Docker.
