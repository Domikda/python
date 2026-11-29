import random

# Hod šestistěnnou kostkou
cislo = random.randint(1, 6)

print(f"Hodil jsi: {cislo}")

if cislo == 6:
    print("Skvělý hod, házíš znovu!")