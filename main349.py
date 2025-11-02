text = input('впишіть текст: ')
text = text.split()[::-1]
text = ' '.join(text)
print(text)