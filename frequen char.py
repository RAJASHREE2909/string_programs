word = "management"

max_count = 0
result = ""

for i in word:
    count = word.count(i)

    if count > max_count or (count == max_count and i < result):
        max_count = count
        result = i

print(result)