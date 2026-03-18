def greet_patient(name):
    print(f"Dobrý den, pane/paní {name}!")


def has_fever(tempreature):
    print(f"Teplota v °C: {tempreature}")

    temp_far = celsius_to_fahrenheit(tempreature)

    print(f"Teplota v °F: {temp_far}")
    if tempreature >= 38.0:
        return True
    else:
        return False

def celsius_to_fahrenheit(temp_c):
     f = (temp_c * (9/5)) + 32
     return f


greet_patient("Jan Novák")
has_fever(36.5)
temp_c = 36.5
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f:.1f}°F")

