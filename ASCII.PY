word = input("Enter a string: ")

total = 0

for i in word:
    total += ord(i)

if total % 4 == 0 and total % 5 == 0:
    print(total)
else:
    print("NA")