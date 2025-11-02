n = input('впишіть щось: ')
list = n.split()
for i in range(len(list)):
    list[i] = list[i].replace(',', '')
z = 0
integer = []
string = []
while z < len(list):
    if list[z].isdigit():
        integer.append(int(list[z]))
    else:
        string.append(list[z])
    z += 1
integer = ''.join(map(str, integer))
string = ''.join(string)
print(f'letters: {len(string)}')
print(f'digits: {len(integer)}')