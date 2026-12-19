#Given a string `Mysore`, remove all vowels and print the resultant string.
a = input("enter name:")
vowels = "aeiouAEIOU"
result = ""
for char in a:
    if char not in vowels:
        result += char
print(result)
