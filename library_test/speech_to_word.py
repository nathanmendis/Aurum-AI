from faster_whisper import WhisperModel
import os

# Specify your audio file
input_file = "WhatsApp Ptt 2026-04-17 at 3.57.35 AM.ogg"

if not os.path.exists(input_file):
    print(f"Error: File '{input_file}' not found.")
else:
    print(f"Transcribing: {input_file}...")
    
    # Load model
    # Force CPU to avoid CUDA DLL issues (cublas64_12.dll)
    model = WhisperModel("base", device="cpu", compute_type="int8")

    # transcribe
    # faster-whisper handles .ogg files if ffmpeg/libav is available
    segments, _ = model.transcribe(input_file)

    print("\nTranscription:")
    for segment in segments:
        print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")