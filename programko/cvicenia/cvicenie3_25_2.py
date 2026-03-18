# def greet():
#     print("Ahoj")
# greet()

"""def greet_patient(name):
    print(f"Dobrý den pan/pani {name}!")
greet_patient("Novák")"""
# tá hodnota v zátvorkách sa predá do vnutra do tej funkcie

""" calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi
patient_bmi = calculate_bmi(85,1.83)
print(patient_bmi)
"""

# measurements = []
# measurements.append(36.5)
# print(measurements)

"""
a = [1, 2, 3]
b = a  # NENÍ copied, jen druhý název pro stejný seznam
b.append(4)
print(a)  # [1, 2, 3, 4]
print(b)  # [1, 2, 3, 4]

# kópia
a = [1, 2, 3]
b = a.copy()   # nebo a[:]
b.append(4)
print(a)  # [1, 2, 3]
print(b)  # [1, 2, 3, 4]
"""


# Z textového řetězce
"""na = list("ACGTTAGC")
print(dna)  # ['A', 'C', 'G', 'T', 'T', 'A', 'G', 'C']

# Ze stringu pomocí split()
data = "Jan,25,Praha"
parts = data.split(",")
print(parts)  # ['Jan', '25', 'Praha']
"""

"""patients = ["Jan", "Marie", "Petr"]
print(patients)
patients[1] = "Pavel"  # OK: list je mutable
print(patients)  # ['Jan', 'Pavel', 'Petr']
"""
word = "Marie"
# word[1] = "A"

#jeden sposob
"""print(word)
print(word.replace("a", "A"))
"""

#druhy sposob
"""print(word[1].upper())
word_list = list(word)
print(word_list)
word_list[1] = "A"
print(word_list)
new_word = "".join(word_list)
print(new_word)
"""




"""names = ["Jan", "Marie", "Petr"]
temperatures = [36.5, 37.2, 38.1]

# Projdi obě seznamy paralelně:
for name, temperature in zip(names, temperatures):
    print(f"{name}: {temperature}°C")
"""

"""
blood_pressure = [120, 125, 118, 130, 135, 128, 122]
maxx = max(blood_pressure)
minn = min(blood_pressure)

count_preasure = 0
for presure in blood_pressure:
    if presure > 130:
        count_preasure += 1
print(f"maximum: {maxx}, minumum: {minn}, počet meraní nad 130 mmHg: {count_preasure}")
days = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]
for day, presure in zip(days, blood_pressure):
    print(f"{day}: {presure} mmHg")
"""

"""patients = ["Jan", "Marie"]
new_patients = ["Petr", "Anna"]
print(patients)
patients.extend(new_patients) #pridava viacej prvkov na rozdiel od append ktory pridava iba jeden
print(patients)"""


"""matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Projdi všechny prvky
for row in matrix:
    for item in row:
        print(item, end=" ")
    print() """ # Nový řádek po každém řádku matrix


"""import copy

original = [[1, 2], [3, 4]]
copied = copy.deepcopy(original)
copied[0][0] = 99

print(original)  # [[1, 2], [3, 4]]
print(copied)    # [[99, 2], [3, 4]]
"""

# Data: [jméno, teplota_den1, teplota_den2, teplota_den3]
temperature_log = [
        ["Jan Novák", 36.5, 36.7, 36.6],
        ["Marie Svobodová", 37.2, 38.1, 38.5],
        ["Petr Dvořák", 36.8, 36.9, 37.0]
]

for pac in temperature_log:
    name = pac[0]
    temperature1 = pac[1]
    temperature2 = pac[2]
    temperature3 = pac[3]
    average =  sum(temperature_log[1:5]) / len(temperature_log[1:5])

