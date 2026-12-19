word = "Abcdef"

if word[0].lower() in "aeiou" and word[-1].lower() not in "aeiou":
    print("Yes")
else:
    print("No")