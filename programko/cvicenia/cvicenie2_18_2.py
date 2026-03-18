"""name = "alice"
new_name = name.upper()       # Vrátí "ALICE", ale nezmění původní!
print(new_name)"""
from operator import length_hint

"""value = "123"

print(type(value))
print(isinstance(value,int))"""

"""value = 123
value_int = int(value)
print(isinstance(value_int,int))
print(isinstance(value_int,str))"""


"""value = "123.99"
value_float = float(value)
print(value_float)"""

"""value = 100
value_str = str(value)
print(value_str)"""



"""jmeno = input("Zadej své jméno: ")
print(f"Ahoj, {jmeno}!")"""




"""print("=== Registrace pacienta ===")
name = input("Jméno: ")
age = input("Věk: ")  # ⚠️ Vrací STRING, ne číslo!
allergies = input("Alergie (oddělené čárkou): ")

print(f"\nPacient: {name}")
print(f"Věk: {age} let")
print(f"Alergie: {allergies}")
"""

"""
teplota = input("Zadaj teplotu vo Farenhajtoch: ")
teplota_float = float(teplota)
celsius = (teplota_float - 32) * 5/9
print(f" {teplota} °F je {celsius} °C")
"""


#ak vieme že sa nam v programe vyskytnu uvodovky použijeme v programe apostrofy a ak sa vyskytuju apostrofy tak použijeme uvodzovky

"""text = "Let's learn more about Python!"
print(text)
length = len(text)
print(f"Text má {length} znaků")
"""

"""print(len("Python"))    # 6
print(len("10"))        # 2 (text, ne číslo!)
print(len("3 + 1"))     # 5 (včetně mezer)
print(len(" "))         # 1 (mezera je znak)
print(len(""))           # 0 (prázdný řetězec)

birth_num = "9501152345"
if len(birth_num) == 10:
    print("Délka rodného čísla je správná")
else:
    print(f"Chyba: očekáváno 10 číslic, máme {len(birth_num)}")
"""


"""heslo = input("zadaj heslo: ")
if len(heslo) > 8:
    print(f"Tvoje heslo má {len(heslo)} znaků")
else:
    print(f"Heslo je příliš krátké!")
"""


"""greeting = "Dobrý den"
name = "Karle"
message = greeting + ", " + name + "!"
# message2 = f"{greeting}, {name}!"
print(message)  # Dobrý den, Karle!
print(f"{greeting}, {name}!")
# print(message2)
"""


"""nemocnica = input("meno nemocnice: ")
oddelenie = input("meno oddelenia: ")

nem_odd = nemocnica + " - " + oddelenie

print("=" * len(nem_odd))
print(nem_odd)
print("=" * len(nem_odd))

"""

"""a = 10
b = 5
print("Sucet:", a+b)
print(f"Součet: {a + b}")
print(f"Je a větší? {a > b}")
print(f"Délka jména: {len('Python')}")"""


"""bmi_weight = float(input("Zadaj váhu: "))
bmi_height = float(input("Zadaj výšku: (v metroch) "))
print(f"BMI: {bmi_weight / (bmi_height ** 2):.1f}")
"""

"""systolic = float(input("Zadaj systolický tlak: "))
diastolic = float(input("Zadaj diastolycký tlak: "))
map1 = (systolic + 2 * diastolic) / 3
print(f"MAP: {map1:.1f} mmHg")
"""

#word = "Python"

# Vypíšeme znaky na pozicích 0, 2, 4
"""for i in [0, 2, 4]:
    char = word[i]
    print(f"Znak na indexu {i}: {word[i]}")
"""
 # Nebo můžeme projít všechny indexy
"""for i in range(len(word)):
    print(f"Index {i}: {word[i]}")
"""

# part = word[1] + word[4]
# print(part)
#
# #podobne ako range (poslednu neberie)
#
# part = word[:3]
# print(part)


"""text = "0123456789"
print(text[::2])    # "02468" (každý druhý znak)
print(text[::-1])   # "9876543210" (otočení)
"""

#??????
# cislo = input("zadaj rodne cislo: ")
# rok = (cislo[:2])
# mesiac = (cislo[2:4])
# den = (cislo[4:6])
#
# print(f"Datum narození: {den}.{int(mesiac) - 50}.{rok}")


