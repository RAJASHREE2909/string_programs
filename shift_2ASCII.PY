word = "HelloWorld"

result = ""

for i in word:
    result += chr(ord(i) + 2)

print(result)