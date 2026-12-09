import sys
from faster_whisper import WhisperModel
audio = sys.argv[1]
model = WhisperModel("tiny", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="es", vad_filter=True)
print("idioma:", info.language, round(info.language_probability, 2), "duracion:", round(info.duration, 1))
for s in list(segments)[:5]:
    print(f"[{s.start:6.1f}-{s.end:6.1f}] {s.text.strip()}")
