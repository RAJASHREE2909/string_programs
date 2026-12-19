word = "level12345"

letters = ""
numbers = ""

for i in word:
    if i.isalpha():
        letters += i
    elif i.isdigit():
        numbers += i

print("Letters:", letters)
print("Numbers:", numbers)