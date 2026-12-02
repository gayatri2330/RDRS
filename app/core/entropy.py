import math
from collections import Counter
from pathlib import Path


def calculate_entropy(data: bytes) -> float:
    """Calculate Shannon entropy of byte data."""

    if not data:
        return 0.0

    total_bytes = len(data)
    byte_counts = Counter(data)

    entropy = 0.0

    for count in byte_counts.values():
        probability = count / total_bytes
        entropy -= probability * math.log2(probability)

    return entropy


def calculate_file_entropy(file_path: str) -> float:
    """Calculate entropy using the first 64 KB of a file."""

    path = Path(file_path)

    with path.open("rb") as file:
        data = file.read(64 * 1024)

    return calculate_entropy(data)


if __name__ == "__main__":
    import os

    normal_file = "data/normal.txt"
    random_file = "data/random_test.bin"

    # Create a disposable random-data test file
    with open(random_file, "wb") as file:
        file.write(os.urandom(64 * 1024))

    print("Normal file entropy:", calculate_file_entropy(normal_file))
    print("Random file entropy:", calculate_file_entropy(random_file))