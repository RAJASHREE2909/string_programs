s = input("enter name:")
v = len(s)
print("Uppercase:", s.upper())
print("lowercase:", s.lower())
print(v)
word = s[::-1]
print(word)
count = 0
for i in s:
    if i.lower() in "aeiou":
        count += 1 
print(count)

#consonents

word = input("enter name:")
count = 0
for i in word:
    if i.isalpha() and i.lower() not in "aeiou":
        count += 1
print(count)

#palindrome

n = input("enter name:")
if n == n[::-1]:
    print("palindrome")
else:
    print("not palindrome")

#replace characters

word = input("enter name:")
a = input("enter character to replace:")
b = input("enter character to replace with:")
result = word.replace(a,b)
print(result)