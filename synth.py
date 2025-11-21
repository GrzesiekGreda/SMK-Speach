"""
Simple cross-platform speech synthesizer CLI and library.

Features:
- Default engine: pyttsx3 (offline, Windows SAPI on Windows).
- Optional gTTS engine (requires internet) to save MP3.
- CLI: --text, --save, --engine, --rate, --voice
"""

from __future__ import annotations
import argparse
import os
import tempfile
from typing import Optional


def speak_text(text: str, save_path: Optional[str] = None, engine_name: str = "pyttsx3", rate: Optional[int] = None, voice_name: Optional[str] = None) -> str:
    """Speak `text` or save to `save_path`.

    Returns the path to the file that was saved (if save_path provided) or empty string.
    """
    if not text:
        raise ValueError("text must be non-empty")

    engine_name = (engine_name or "pyttsx3").lower()

    if engine_name == "pyttsx3":
        try:
            import pyttsx3
        except Exception as e:
            raise RuntimeError("pyttsx3 is required for the default engine. Install from requirements.txt") from e

        engine = pyttsx3.init()
        if rate is not None:
            try:
                engine.setProperty('rate', rate)
            except Exception:
                # ignore if backend doesn't support
                pass

        if voice_name:
            try:
                voices = engine.getProperty('voices')
                for v in voices:
                    if voice_name.lower() in (v.name or '').lower() or voice_name.lower() in getattr(v, 'id', '').lower():
                        engine.setProperty('voice', v.id)
                        break
            except Exception:
                pass

        if save_path:
            # pyttsx3 supports save_to_file for drivers that implement it (sapi5 on Windows)
            engine.save_to_file(text, save_path)
            engine.runAndWait()
            return save_path
        else:
            engine.say(text)
            engine.runAndWait()
            return ""

    elif engine_name in ("gtts", "gtts-cli"):
        # gTTS generates mp3 files; requires internet
        try:
            from gtts import gTTS
        except Exception as e:
            raise RuntimeError("gTTS is required for the gtts engine. Install from requirements.txt") from e

        if not save_path:
            # create a temp mp3 and play
            fd, temp_path = tempfile.mkstemp(suffix='.mp3')
            os.close(fd)
            save_path = temp_path

        tts = gTTS(text=text, lang='en')
        tts.save(save_path)
        return save_path

    else:
        raise ValueError(f"Unknown engine: {engine_name}")


def _cli() -> None:
    parser = argparse.ArgumentParser(description='Simple speech synthesizer')
    parser.add_argument('--text', '-t', help='Text to speak', required=True)
    parser.add_argument('--save', '-s', help='Optional path to save audio (wav for pyttsx3, mp3 for gTTS)')
    parser.add_argument('--engine', '-e', default='pyttsx3', help='Engine to use: pyttsx3 (default) or gtts')
    parser.add_argument('--rate', type=int, help='Speech rate (words per minute)')
    parser.add_argument('--voice', help='Substring of voice name or id to select')

    args = parser.parse_args()

    out = speak_text(args.text, save_path=args.save, engine_name=args.engine, rate=args.rate, voice_name=args.voice)
    if out:
        print(f"Saved audio to: {out}")


if __name__ == '__main__':
    _cli()
