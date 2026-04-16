# 🌐 Web Components & Admin Dashboard

This document outlines the UI/UX architecture for both the **Borrower (User)** and the **Bank Administrator (Admin)**.

---

## 👤 1. Borrower Interface (User-Side)
Experimental, high-tech, and minimal friction.

### Key Components:
- **`VideoWindow.jsx`**: Displays the user's camera feed with overlay markers for face/ID position.
- **`LiveTranscript.jsx`**: A scrolling text component that shows the user's speech and the AI's responses in real-time.
- **`DataSidepane.jsx`**: A "Magic Form" that highlights fields (Name, Income, etc.) in green as they are extracted by the AI.
- **`ChallengeOverlay.jsx`**: A modal that appears during the "Handwritten Challenge" phase, displaying the 4-digit code.
- **`OfferSplash.jsx`**: A celebratory component for the final loan approval with confetti and EMI sliders.
- **`LoanFormSummary.jsx`**: A downloadable "Zero-Form" summary. Once the call is ends, the AI populates a formal PDF-like view on the screen using the extracted transcript data for the user to sign and confirm.

---

## 🛠️ 2. Admin Dashboard (Bank-Side)
A robust management portal built for oversight and audit.

### Key Features & Views:
#### A. User Management
- **Add User**: Form to enter Name, Phone, and Email.
- **Gmail API Integration**: Buttons to "Send Invitation Link".
  - *Logic*: Generates a unique UUID and sends a pre-templated email using the Gmail API.
- **User List**: Table showing `Status` (Invited, Ongoing, Completed, Rejected).

#### B. Audit & Compliance View
- **Call Repository**: Click on a user to see:
    - **Video Recording**: S3/Local storage link to the call.
    - **Full Transcript**: Timestamped log of the entire conversation.
    - **KYC Evidence**: Snapshots of the Aadhaar card and the Handwritten Challenge paper.
- **Logs**: Backend system logs for debugging API latencies or AI errors.

#### C. Decision Analytics
- **Trust Score Breakdown**: Visualization of why a user was approved/rejected.
- **Fraud Heatmap**: Alerts for location mismatches or liveness failures.

---

## 📧 3. Gmail API Workflow
1. Use `google-auth-oauthlib` to authenticate the Admin.
2. Endpoint: `POST /api/v1/admin/send-link`.
3. Template:
   > "Hello [Name], your loan application link is ready: https://onboarding.ai/start/[UUID]"
4. Attach the UUID to a new session in the database.

---

## 🎨 4. Implementation Stack
- **Framework**: React.js with Tailwind CSS.
- **State Management**: Zustand or Redux (to handle real-time WebSocket updates).
- **Video**: WebRTC for live stream; `MediaRecorder` API for saving call clips to the server.
- **UI Kit**: Shadcn/UI for professional tables and modals.
