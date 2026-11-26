import random


# Proměnné (ingredience)
jidlo_1 = "rohlík se šunkou"
jidlo_2 = "jablko"
jidlo_3 = "čokoláda"

piti_1 = "voda"
piti_2 = "džus"

# Náhodný výběr z možností
vybrane_jidlo = random.choice([jidlo_1, jidlo_2, jidlo_3])
vybrane_piti = random.choice([piti_1, piti_2])

# Výpis výsledku
print(f"Dneska si k svačině dáš {vybrane_jidlo} a k tomu {vybrane_piti}.")

# Podmínka podle toho, co padlo
if vybrane_jidlo == jidlo_3:
    print("Pozor, samý cukr!")