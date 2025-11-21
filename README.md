# Simple Speech Synthesizer

This small Python project provides a cross-platform speech synthesizer CLI and library.

Features
- Default engine: pyttsx3 (offline, works on Windows using SAPI).
- Optional engine: gTTS (Google Text-to-Speech) to save MP3 files (requires internet).

Quick start

1. Create and activate a Python virtual environment.

2. Install dependencies:

   pip install -r requirements.txt

3. Run the CLI:

   python synth.py --text "Hello, world!"

4. Save an audio file (WAV or MP3):

   python synth.py --text "Save this" --save output.wav

Notes
- On Windows the default engine (`pyttsx3`) uses the system SAPI and should speak audio directly.
- If `--save` is provided, the file will be written instead of being played in real-time.

License: MIT
