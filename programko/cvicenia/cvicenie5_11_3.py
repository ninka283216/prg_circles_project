#
# n-tice
#
"""rates = [58, 64, 72]

for i, value in enumerate(rates):
    print(i, value)
"""
#
# list comprehension
#

# heart_rates = [58, 64, 72, 102]
# """rates_plus_one = []
#
# for rate in heart_rates:
#     rates_plus_one.append(rate + 1)
# """
# #všeobecná šablona: [VYRAZ for PRVEK in SEZNAM]
# rates_plus_one = [rate + 1 for rate in heart_rates]
#
# print(rates_plus_one)



# heart_rates = [58, 64, 72, 102, 98, 110, 76, 59]
# """warning_rates = []
#
# for rate in heart_rates:
#     if rate < 60 or rate > 100:
#         warning_rates.append(rate)
# """
#
# # #všeobecná šablona: [VYRAZ for PRVEK in SEZNAM if PODMINKA]
# warning_rates = [rate for rate in heart_rates if rate < 60 or rate > 100]
# print(warning_rates)



"""records = [
    ("ORD-001", 2, 499),
    ("ORD-002", 8, 149),
    ("ORD-003", 1, 1299),
    ("ORD-004", 5, 89),
    ("ORD-005", 10, 59),
]

big_order = []
for name, count, price in records:
    if count >= 5 or price >= 1000:
        big_order.append((name, count, price))
print(big_order)
# big_order = [(name,count,price) for name, count, price in records if count >= 5 or price >=  1000]
# print(big_order)
"""


#open files

# with open("data/lab_notes.txt", mode="r", encoding="utf-8") as file:
#     content = file.read()
# print(content)

# citanie riadkov

# with open("data/lab_notes.txt", "r") as file:
#     first_line = file.readline()
#     second_line = file.readline()
# print(first_line)
# print(second_line)


#csv

# with open("data/products_comma.csv", "r") as file:
#     lines = file.readlines()
#
# header = lines[0].strip().split(",")
# rows = [line.strip().split(",") for line in lines[1:]]
#
# print(header)
# print(rows[0]) #nacitane ako string treba tie cisla potom previest na int
# # first_row = rows[0]
# # heart_rate = int(first_row[1])
# # spo2 = int(first_row[2])
# # print(heart_rate, spo2)

#import json

# with open("data/limits.json", "r") as file:
#     limits = json.load(file)
#
# print(limits)
# print(type(limits))


# uzivatel = {
#     "jmeno": "Anna",
#     "vek": 21,
#     "obor": "biomedicinske inzenyrstvi",
# }
#
# with open("data/uzivatel.json", "w") as file:
#     json.dump(uzivatel, file, indent=4)



import json

# --- 1) Načtení měření ---
measurements = []
with open("data/measurements.csv", "r", encoding="utf-8") as f:
    header = [h.strip() for h in f.readline().split(";")]

    for line in f:
        parts = [p.strip() for p in line.split(";")]
        record = dict(zip(header, parts))

        # převedeme číselné hodnoty
        record["heart_rate"] = int(record["heart_rate"])
        record["spo2"] = int(record["spo2"])

        measurements.append(record)

# --- 2) Načtení limitů ---
with open("data/limits.json", "r", encoding="utf-8") as f:
    limits = json.load(f)

# --- 3) Určení rizikových pacientů ---
risk_patients = []
for m in measurements:
    hr = m["heart_rate"]
    spo2 = m["spo2"]

    risky = (
        hr < limits["heart_rate_min"] or
        hr > limits["heart_rate_max"] or
        spo2 < limits["spo2_min"]
    )

    if risky:
        risk_patients.append(m)

# --- 4) Uložení rizikových pacientů ---
with open("data/risk_patients.csv", "w", encoding="utf-8") as f:
    f.write(";".join(header) + "\n")
    for m in risk_patients:
        row = ";".join(str(m[h]) for h in header)
        f.write(row + "\n")

# --- 5) Souhrn ---
summary = {
    "total_measurements": len(measurements),
    "risk_measurements": len(risk_patients)
}

with open("data/summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4, ensure_ascii=False)
