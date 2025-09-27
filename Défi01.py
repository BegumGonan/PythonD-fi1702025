from random import randint

rn = randint(1, 10)
# print(rn)
n = int(input("Donne un nombre de 1 à 10: "))
t = 1

while (rn != n) and (t < 3):
    if n < rn:
        print("Votre chiffre est trop petit.")
    else:
        print("Votre chiffre est trop grand.")

    n = int(input("Donnez moi un chiffre entre 1 et 10: "))
    t += 1

if rn == n:
    print(f"WEOW! Vous avez gagner avec {t} tentative(s)")
else:
    print(f"Vous avez perdue. La bonne réponse était: {rn}")