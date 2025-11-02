
text = input("введіть закодований тест: ")
max_word = text.split()


char = list(text)
iterations = len(max(max_word, key=len))


n = 0
while n < len(char):
    if 'a' <= char[n] <= 'z':
        shifted = (ord(char[n]) - ord('a') + iterations + 26) % 26 + ord('a')
        char[n] = chr(shifted)
    elif 'A' <= char[n] <= 'Z':
        shifted = (ord(char[n]) - ord('A') + iterations + 26) % 26 + ord('A')
        char[n] = chr(shifted)
    n += 1
print(''.join(char))