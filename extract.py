word = "abc123xyz456"

total = 0

for i in word:
    if i.isdigit():
        total += int(i)

print(total)