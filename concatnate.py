word = "hello123world456"

num = ""
total = 0

for i in word:
    if i.isdigit():
        num += i
    else:
        if num != "":
            total += int(num)
            num = ""

if num != "":
    total += int(num)

print(total)