VALUE = {
    '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
    'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15, 'G': 16, 'H': 17, 'I': 18,
    'J': 19, 'K': 20, 'L': 21, 'M': 22, 'N': 23, 'O': 24, 'P': 25, 'Q': 26, 'R': 27,
    'S': 28, 'T': 29, 'U': 30, 'V': 31, 'W': 32, 'X': 33, 'Y': 34, 'Z': 35
}
n = input("введіть число: ")
sistema = input("введіть дві системи счислення через пробіл (від 2 до 36): ")

is_negative = n.startswith('-')
if is_negative:
    n = n[1:]

n_list = [VALUE[d.upper()] for d in str(n)]
sistema_list = list(map(int, str(sistema).split()))
h = 0
while h < len(n_list):
    n_list[h] = n_list[h] * (sistema_list[0] ** (len(n_list) - h - 1))
    h += 1
result = sum(n_list)

answer = []
while result > 0:
    remainder = result % sistema_list[1]
    answer.append(remainder)
    result //= sistema_list[1]
answer = answer[::-1]

if is_negative:
    answer.insert(0, '-')

char = ''.join(map(str, answer))
print("Результат:", char)
