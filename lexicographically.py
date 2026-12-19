word = "welcometojava"

substrings = []

for i in range(len(word) - 2):
    substrings.append(word[i:i+3])

print("Smallest:", min(substrings))
print("Largest:", max(substrings))