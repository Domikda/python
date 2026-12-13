# Zeptá se na aktuální hodinu a minuty
hodina = int(input("Kolik je teď hodin? (0-23): "))
minuta = int(input("Kolik je teď minut? (0-59): "))

# Další vlak pojede v další celou hodinu
dalsi_vlak = hodina + 1
if dalsi_vlak == 24:
    dalsi_vlak = 0

# Kolik minut zbývá do další celé hodiny
zbyva_minut = 60 - minuta

print(f"Je {hodina}:{minuta:02d}. Další vlak ti jede v {dalsi_vlak}:00 za {zbyva_minut} minut.")