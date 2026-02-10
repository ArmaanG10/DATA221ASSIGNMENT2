from collections import Counter

def question_2():
    with open('sample-file.txt', 'r') as f:
        text = f.read().lower()

    tokens = text.split()
    cleaned_tokens = []
    for t in tokens:
        clean = t.strip('!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~')
        if len([c for c in clean if c.isalpha()]) >= 2:
            cleaned_tokens.append(clean)

    # Construct Bigrams
    bigrams = [f"{cleaned_tokens[i]} {cleaned_tokens[i + 1]}" for i in range(len(cleaned_tokens) - 1)]

    counts = Counter(bigrams).most_common(5)
    for bigram, count in counts:
        print(f"{bigram} -> {count}")


question_2()