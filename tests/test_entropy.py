import sys
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.core.entropy import calculate_entropy, calculate_file_entropy


def test_empty_data():
    assert calculate_entropy(b"") == 0.0


def test_repeated_data():
    assert calculate_entropy(b"aaaaaa") == 0.0


def test_all_byte_values():
    data = bytes(range(256))
    assert calculate_entropy(data) == 8.0


def test_normal_text():
    data = b"This is a normal text file."
    entropy = calculate_entropy(data)

def test_file_entropy(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("This is a safe file entropy test.", encoding="utf-8")

    entropy = calculate_file_entropy(str(test_file))

    assert 0 < entropy < 8