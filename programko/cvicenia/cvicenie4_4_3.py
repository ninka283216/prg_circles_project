
# try:
#     age = len(input("Zadaj vek: "))
# except ValueError as e:
#     print(f"Neplatný vstup: {e}")

"""number_text = "12x"
try:
    number = int(number_text)
    print(number * 2)
except ValueError as e:
    print(f"Neplatné číslo: {e}")
"""

"""counter = 5

while counter > 0:
    print(f"Odpočet: {counter}")
    counter -= 1 # Důležité! Snížíme counter

print("Start!")
"""

# heart_rate = 120
#
# while heart_rate > 60:
#     print(f"Tep: {heart_rate} bpm")
#     heart_rate -= 5
# print(f"Tep normalizován.")


"""counter = 0

while counter < 5:
    print(counter)
    # CHYBA: Zapomněli jsme zvýšit counter!
    # Podmínka bude pořád True (0 < 5)

# Program se NIKDY nedostane sem!
"""


# counter = 0
#
# while counter < 10:
#     print(counter)
#
#     if counter == 5:
#         print("Našli jsme 5, končíme!")
#         break # Ukončí cyklus
#
#     counter += 1
#
# print("Konec") # Sem skočí po break



# counter = 0
#
# while counter < 5:
#     counter += 1 # Důležité dát PŘED continue!
#
#     if counter == 3:
#         print("Přeskakuji 3")
#         continue # Přeskočí zbytek, vrátí se na while
#
#     print(f"Číslo: {counter}")
#
# print("Konec")


"""# Hledání v seznamu – break při nálezu
patients = ["Jan", "Marie", "Petr", "Anna"]

for patient in patients:
    if patient == "Petr":
        print(f"Found {patient}")
        break # Ukončí cyklus
    print(f"Checking {patient}...")
"""

# ??????????
# numbers = [4, 9, 5, 6, 8, 7, 2, 3]
#
# index = 0
# while index < len(numbers) :
#     print(numbers[index])
#     index += 1
#     if index % 3 == 0:
#         print("Přeskakuji 3")
#         continue
#     if numbers == 7:
#         print(f"cyklus skončil kvůli sedmičce")
#         break
#
# print(f"cyklus došel na konec seznamu")



"""diagnozy = ["I10", "E11", "I10", "J45", "E11", "N39"]
unikatni_mereni = set(diagnozy)
print(len(unikatni_mereni))
if "J45" in diagnozy:
   print("Diagnoza J45 tam je")
print("J45" in diagnozy)
"""


"""hashtagy_a = {"python", "programovani", "ai", "tips"}
hashtagy_b = {"ai", "data", "python", "vizualizace"}
print(hashtagy_a | hashtagy_b)
print(hashtagy_a & hashtagy_b)
print(hashtagy_a - hashtagy_b)
"""


"""patient = {}

# Přidávání hodnot do prázdného slovníku
patient["name"] = "Jan Novák"
patient["age"] = 45
patient["diagnosis"] = "Diabetes"

print(patient)
"""

# book = {}
# book["title"] = "1984"
# book["author"] = "George Orwell"
# book["year"] = 1949
# print(book)
# book["year"] = 1950
# print(book)
# book["available"] = True
# print(book)

# ???????
"""prodeje = {"leden": 120, "unor": 95, "brezen": 140}
# s = 0
for key, value in prodeje.items():
    print(f"{key}: {value} ks")
    # s += value
# print(f"celkový součet prodejů: {s}")
print(sum(prodeje.values()))
max_prodej = prodeje["leden"]
max_mnesic = "leden"
for key, values in prodeje.items():
    print(f"{key}: {value} ks")
    if value > max_prodej:
        max_prodej = value
        max_mnesic = max(value)
        print(f"měsíc s nejvyšším prodejem: {max(value)}")

# print(f"měsíc s nejvyšším prodejem: {max(prodeje, key=prodeje.get)}")
"""




import random

secret = random.randint(1,20)
hadane_cislo = int(input("Zadaj hádané číslo: "))

while True:
    if hadane_cislo == secret:
        print(f"Uhádol si! Cislo bolo {secret}")
        break
    elif hadane_cislo < secret:
        print(f"Vyšší!")
    else:
        print(f"Nižší!")
    hadane_cislo = int(input("Zadaj hádané číslo: "))







