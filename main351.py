n = input('впишіть числа через зірочку: ')
b = []
for i in n:
    b.append(i)
for i in b:
    if i == '*':
        b.remove(i)
numbers = []
result = 1
for item in b:
    result *= int(item)
print((result))