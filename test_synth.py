import os
import subprocess
import sys


def test_save_file(tmp_path):
    out = tmp_path / "tts_test.wav"
    python = sys.executable
    cmd = [python, "synth.py", "--text", "unit test", "--save", str(out)]
    res = subprocess.run(cmd, cwd=os.path.dirname(__file__), capture_output=True, text=True)
    assert res.returncode == 0, f"process failed: {res.stderr}"
    assert out.exists() and out.stat().st_size > 0
