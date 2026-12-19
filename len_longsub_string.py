word = "abcabcbb"

result = ""

max_length = 0

for i in word:
    if i in result:
        result = result[result.index(i) + 1:]

    result += i

    max_length = max(max_length, len(result))

print(max_length)