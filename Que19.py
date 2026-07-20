s = "programming"
duplicates = []

for char in s:
    if s.count(char) > 1 and char not in duplicates:
        duplicates.append(char)
        print(f"{char} -> {s.count(char)}")