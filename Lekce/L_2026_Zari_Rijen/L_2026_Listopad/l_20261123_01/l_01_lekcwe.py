# Soubor: pozdrav.py
print("Ahoj světe! Vítejte v kurzu Pythonu.")



print("Python", "je", "skvělý")               # Vypíše: Python je skvělý
print("2026", "11", "12", sep="-")            # Vypíše: 2026-11-12
print("Načítám data", end="... ")
print("Hotovo!")                              # Vypíše na stejný řádek: Načítám data... Hotovo!
print()                                       # Prázdný print() pouze odřádkuje


jmeno = input("Zadejte své jméno: ")
print("Těší mě,", jmeno)


skore = 0          # Zavedení proměnné skore s hodnotou 0
skore = skore + 10 # Zvýšení hodnoty o 10 (nyní 10)



# Stejná výchozí hodnota pro více proměnných
body_domaci = body_hoste = 0

# Rozbalení více hodnot na jednom řádku (počet stran musí sedět)
sirka, vyska = 1920, 1080




leva_kapsa = "klíče"
prava_kapsa = "mobil"

# Elegantní pythonovské prohození hodnot
leva_kapsa, prava_kapsa = prava_kapsa, leva_kapsa

print(leva_kapsa)   # mobil
print(prava_kapsa)  # klíče