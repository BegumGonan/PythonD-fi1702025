from random import randint

LETTERS = ["a", "b", "c", "d", "e", "f"]
letters = []
l = 4

for _ in range(4):
    i = randint(0, len(LETTERS) - 1)
    letters.append(LETTERS[i])

ug = input("Veuillez entez votre combination: ")

while len(list(ug)) != l:
    ug = input("Veuillez entez votre combination: ")
    list(ug)

print(LETTERS)
print(letters)