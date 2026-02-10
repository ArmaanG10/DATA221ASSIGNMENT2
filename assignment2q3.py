import re

def question_3():
    with open('sample-file.txt', 'r') as f:
        lines = f.readlines()

    normalized_map = {}
    for i, line in enumerate(lines, 1):
        # Remove all whitespace and punctuation, then lowercase
        norm = re.sub(r'[\W_]+', '', line).lower()
        if norm:
            if norm not in normalized_map:
                normalized_map[norm] = []
            normalized_map[norm].append((i, line.strip()))

    # Filter for sets with more than one line
    duplicate_sets = [v for v in normalized_map.values() if len(v) > 1]

    print(f"Number of near-duplicate sets: {len(duplicate_sets)}")
    for s in duplicate_sets[:2]:
        print(f"Set: {s}")


question_3()