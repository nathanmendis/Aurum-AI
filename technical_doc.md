# 📄 Technical Design Document: Agentic AI Video KYC & Loan Onboarding

## 🏗️ Project Overview

This project is an end-to-end, AI-driven loan origination system that replaces traditional forms with a live, interactive video conversation. It leverages state-of-the-art Speech-to-Text (STT), Large Language Models (LLM), and Computer Vision (CV) to automate data capture, KYC verification, and risk assessment.

---

## 📜 1. Problem Statement
*(As provided in the Problem Statement 3 description)*
The system solves digital loan origination challenges (drop-offs, fraud, operational overhead) by providing a secure, intelligent interact channel for real-time onboarding and instant matching.

---

## 🗺️ 2. Project Documentation Index

| Document | Description |
|----------|-------------|
| [🚀 Implementation Plan](./docs/implementation_plan.md) | Phased roadmap focusing on **Poetry** & **Docker**. |
| [🏗️ UML Diagrams](./docs/uml.md) | Sequence and Class diagrams of the architecture. |
| [🔀 Data Flow Diagrams](./docs/dfd.md) | How data moves from Audio Step to Final Offer. |
| [🔌 API Details](./docs/api_details.md) | FastAPI endpoints and WebSocket schemas. |
| [🧠 ML Module](./docs/ml.md) | STT (Whisper) and LLM (Llama-3) logic + Workflows. |
| [👁️ CV Module](./docs/cv.md) | Vision, Liveness, and Handwritten Digit OCR logic. |
| [🪪 KYC Module](./docs/kyc.md) | Aadhaar validation, Match logic, and State Machine. |
| [🗺️ Flowcharts](./docs/flowcharts.md) | Visual User Journey and Decision Engine logic. |
| [🏆 Selling Points](./docs/selling_points.md) | The "Winning Pitch" for judges and investors. |
| [🌐 Web Components](./docs/web.md) | UI/UX details and Admin Dashboard features. |
| [🤖 Agent Build Guide](./docs/agent_working.md) | Step-by-step manual for **Poetry/Docker** execution. |
| [🚀 Bonus Features](./docs/bonus_features.md) | Vernacular support, Duress detection, and more. |

---

## 🧠 3. Verification: Scalability & Practicality Analysis

### **✅ Is it Scalable?**
- **Infrastructure**: Built on **FastAPI (Asynchronous)** for high concurrency.
- **Environment**: All dependencies are locked via **Poetry** for reproducible builds.
- **Deployment**: Full **Dockerization** support for seamless cloud deployment (AWS/Azure/GCP).
- **Stateless Design**: Optimized for auto-scaling containers.

### **✅ Is it Practical?**
- **Triple-Layer Security**: The **Handwritten Challenge** is a real-world defense against deepfake spoofing.
- **Edge-Case Handling**: Pre-processing for ID cards handles varied user environments.

### **🔥 The "WOW" Factor**
- **Zero-Form Experience**: User talks, form "auto-fills" live.
- **Interactive Security**: The AI directs the user to write codes and show ID card details.

---

## 🔄 4. Key Functional Flow
1. **Entry**: Admin sends link via Gmail API $\rightarrow$ User entry.
2. **Interview**: LLM extracts data from vernacular audio (EN, HI, MR).
3. **Verification**: 
    - Liveness check + Face Match.
    - Aadhaar OCR extraction.
    - **Handwritten Challenge** verification.
4. **Decisioning**: Trust score determines the offer.
5. **Offer**: Instant approval display on React UI.

---

## 🏁 5. Judging Criteria Target
- **Digitization**: 100% Paperless with minimal manual input.
- **Accuracy**: Triple-Layer verification ensures >95% fraud detection.
- **Reliability**: Locked dependencies via Poetry and Containerized via Docker.
