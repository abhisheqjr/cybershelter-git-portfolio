# Improved: now documents expected usage and purpose of each function
# word_counter.py
# Counts how many times each word appears in a sentence, using a dictionary.

def count_words(sentence):
    """Return a dictionary mapping each word to how many times it appears."""
    words = sentence.lower().split()
    frequency = {}
    for word in words:
        cleaned = word.strip(".,!?;:\"'")
        if cleaned == "":
            continue
        if cleaned in frequency:
            frequency[cleaned] += 1
        else:
            frequency[cleaned] = 1
    return frequency


def main():
    test_cases = [
        "the quick brown fox jumps over the lazy dog the fox runs",
        "",
        "Hello, hello! HELLO?",
        "one",
    ]
    for case in test_cases:
        print(f"Sentence: {case!r}")
        print(f"Word counts: {count_words(case)}")
        print()


if __name__ == "__main__":
    main()
