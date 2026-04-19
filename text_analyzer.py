from collections import Counter
from pathlib import Path
import string


def analyze_text(file_path):
    try:
        text = file_path.read_text(encoding="utf-8").lower()
    except FileNotFoundError:
        print("Error: File not found ->", file_path)
        return None

    text = text.translate(str.maketrans("", "", string.punctuation))

    words = text.split()
    words_count = len(words)
    unique_words_count = len(set(words))

    freq = Counter(words)
    top5 = freq.most_common(5)

    return words_count, unique_words_count, top5


if __name__ == "__main__":
    file = Path(__file__).parent / "sample.txt"
    result = analyze_text(file)
    if result:
        wc, uwc, top = analyze_text(file)
        print("Total words:", wc)
        print("Unique words:", uwc)
        print("Top 5:", top)
