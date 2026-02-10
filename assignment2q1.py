import re
from collections import Counter


def question_1():
    with open('sample-file.txt', 'r') as f:
        text = f.read().lower()

    # Split into tokens
    tokens = text.split()
    cleaned_tokens = []

    for token in tokens:
        # Remove punctuation from beginning/end
        clean = token.strip('!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~')
        # Keep only if contains at least 2 alphabetic characters
        if len([c for c in clean if c.isalpha()]) >= 2:
            cleaned_tokens.append(clean)

    counts = Counter(cleaned_tokens).most_common(10)
    for word, count in counts:
        print(f"{word} -> {count}")


question_1()