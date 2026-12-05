import random

# Slova, ze kterých se heslo poskládá
pridavna_jmena = ["Rychly", "Modry", "Tichy", "Vesely", "Silny"]
podstatna_jmena = ["Tygr", "Orel", "Vlk", "Lev", "Drak"]
znaky = ["!", "?", "#", "$", "*"]

# Náhodný výběr z každé skupiny
slovo_1 = random.choice(pridavna_jmena)
slovo_2 = random.choice(podstatna_jmena)
cislo = random.randint(10, 99)
znak = random.choice(znaky)

# Spojení do jednoho hesla
heslo = f"{slovo_1}{slovo_2}{cislo}{znak}"

print(f"Tvoje nové bezpečné heslo je: {heslo}")