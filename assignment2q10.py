def find_lines_containing(filename, keyword):
    results = []
    with open(filename, 'r') as f:
        for i, line in enumerate(f, 1):
            if keyword.lower() in line.lower():
                results.append((i, line.strip()))
    return results

matches = find_lines_containing('sample-file.txt', 'lorem')
print(len(matches))
for num, text in matches[:3]:
    print(f"{num} {text}")