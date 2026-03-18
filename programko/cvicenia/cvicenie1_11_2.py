'''print('hello python')
#komentar
print('ahoj')'''

'''name = 'Petr'
age = '20'
print (name, age)
print(f'vek: {age}') # f-string: elegantnejsi zpusob vypisu promennych'''

'''course = 'Algoritmizace'
print(f'vítejte v kurzu {course}')
print('vítejte v kurzu',course)'''

'''height= 1.83
weight= 83

bmi= weight / (height ** 2)
print (f'BMI je {bmi}')'''

'''MONTHS = 12
TAX_RATE_PCT = 15
monthly_income = 25000

rocni_prijem = MONTHS * monthly_income
#print(rocni_prijem)
procenta = TAX_RATE_PCT / 100
#print (procenta)
celova_dan = rocni_prijem * procenta
#print (celova_dan)
print(f'roční prijem je {rocni_prijem}', f'a celkova dan je {celova_dan}')'''


'''#print(5>=4)
tempreature = 38.5
has_fever = tempreature >= 37
print( has_fever)'''

#zoznamy
'''temperatures = [36.6, 37.2, 38.1, 36.9, 37.5]

first_value = temperatures [0]
print(first_value)
second_value = temperatures [3]
print(second_value)

tempreature_counts = len(temperatures)
print(tempreature_counts)'''


#print(len('python'))

'''number = 10
if number > 5:
    print('cislo je vacsie nez 5')
else:
    print('cislo je mensie alebo rovne ako 5')

tempreature = 38.5
if tempreature > 38:
    print('Pacient ma horucku')
else:
    print('pacient nema horucku')
'''

'''heart_rate= 105
TACHYCARDIA_LIMIT = 100
if heart_rate > TACHYCARDIA_LIMIT:
    print(f'zrychleny tep: {heart_rate} tepu/minutu (limit: {TACHYCARDIA_LIMIT})')
else:
    print('srdeční frekvence v norme')'''


'''n=5
word = 'Ahoj'
for i in range(n):
    print(f'Ahoj')
    #print(f'Ahoj {i}') # aj s ocislovaním
    #print(f'{word} {i}')'''


'''fruits = ["jablko", "hruška", "banán", "pomeranč"]
for fruit in fruits:
    print(fruit)
'''

'''lozko= [0,1,2,3,4,5,6,7,8,9]
for i in lozko:
    print (f'lozko c. {i}')
'''

#zistovanie horucky
'''temperatures = [36.6, 37.2, 38.1, 36.9, 37.5]
for tempreature in temperatures:
    if tempreature >= 38:
        print (f'horecka: {tempreature}')
    else:
        print(f'memá horecku: {tempreature}')
'''

#zistovanie poctu horuciek
'''temperatures = [36.6, 37.2, 38.1, 36.9, 37.5]
fever_count = 0
for tempreature in temperatures:
    if tempreature >= 38:
        print (f'horecka: {tempreature}')
        #fever_count = fever_count + 1
        fever_count += 1

    else:
        print(f'memá horecku: {tempreature}')
print(f'pocet horuciek: {fever_count}')'''


#dva rozne zapisy na urcovanie glykemie
glucose_levels = [4.5, 6.2, 3.8, 5.1, 7.5, 4.9]
glucose_count = 0
'''for glucose_level in glucose_levels:
    if glucose_level < 3.9:
        print(f'Hypoglykémie: {glucose_level} mmol/l')
    elif glucose_level > 5.6:
        print(f'Hyperglykémie: {glucose_level} mmol/l')
    else:
        print(f'V normě: {glucose_level} mmol/l')
 '''
for glucose_level in glucose_levels:
    if glucose_level < 3.9:
        print(f'Hypoglykémie: {glucose_level} mmol/l')
    else: #da sa nahradit aj elif-om
        if glucose_level > 5.6:
            print(f'Hyperglykémie: {glucose_level} mmol/l')
        else:
            print(f'V normě: {glucose_level} mmol/l')

