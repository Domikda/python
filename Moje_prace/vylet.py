import random

# Kam se může jet
mozne_mista = ["hory", "město", "les", "přehrada"]
vybrane_misto = random.choice(mozne_mista)

# Jaké je počasí
mozne_pocasi = ["slunečno", "zataženo", "chladno"]
aktualni_pocasi = random.choice(mozne_pocasi)

# Výpis plánu na výlet
print(f"Dnešní tip na výlet: {vybrane_misto}")
print(f"Počasí: {aktualni_pocasi}")

# Podmínka podle počasí
if aktualni_pocasi == "slunečno":
    print("Nezapomeň si pití, čepici a brýle!")
elif aktualni_pocasi == "chladno":
    print("Vezmi si teplejší bundu.")
else:
    print("Hoď do batohu mikinu a vyraz.")