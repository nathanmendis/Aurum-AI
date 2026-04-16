# 👁️ CV Module: Vision & Liveness

This module handles video frames for face identification, liveness, and handwritten digit recognition.

---

### Workflow Diagram: Unified CV Pipeline
```mermaid
graph TD
    A[Video Stream] --> B[Face Mesh Liveness]
    B --> C[Face Matching: Live vs ID]
    A --> D[ID Card Pre-processing]
    D --> E[Aadhaar Face Extraction]
    A --> F[Challenge: Handwritten Digit OCR]
    F --> G[Verification Result]
```

## 🎭 1. Face Analysis & Liveness
- **Live vs ID**: Compares the enrollment frame with the Aadhaar card photo using Siamese Networks (FaceNet/DeepFace).
- **Behavioral Liveness**: Detecting natural micro-motions that static photos/video loops lack.

## ✍️ 2. Handwritten Digit Recognition (NEW)
**Objective**: Verify the "Challenge Code" written by the user on paper.

### Implementation Logic:
1. **Detection**: Use OpenCV to find the "White Page" in the frame (Contour detection).
2. **Segmentation**: Identify and crop the area with the handwritten ink.
3. **Inference**:
   - Option A: Use a pre-trained **MNIST-based CNN** for simple digits.
   - Option B: Use **Tesseract's `--psm 6` or `7`** mode for handwritten text blocks.
4. **Validation**: Check if `Read_Number == Challenge_Number`.

---

## 🔍 3. Pre-processing for Aadhaar OCR
1. **Grayscale & Gaussian Blur**: Reduce sensor noise.
2. **Perspective Transform**: Straighten the ID card if held at an angle (using 4-corner detection).
3. **Adaptive Thresholding**: Handle uneven lighting conditions typical in home video calls.

---

## ⚡ Execution Strategy
- **Stage 1**: Continuous Face Liveness.
- **Stage 2**: On-demand Aadhaar extraction (triggered by "Capture ID" button).
- **Stage 3**: On-demand Challenge validation (triggered by "Verify Code" button).
