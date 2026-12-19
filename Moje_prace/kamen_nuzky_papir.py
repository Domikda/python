import random

moznosti = ["kamen", "nuzky", "papir"]

while True:
    pc = random.choice(moznosti)
    ty = input("\nVyber (kamen, nuzky, papir): ").lower().strip()

    if ty not in moznosti:
        print("Neplatná volba, zkus kamen, nuzky nebo papir.")
        continue

    print(f"Počítač zvolil: {pc}")

    if ty == pc:
        print("Remíza! Hrajeme dál.")
    elif (ty == "kamen" and pc == "nuzky") or (ty == "nuzky" and pc == "papir") or (ty == "papir" and pc == "kamen"):
        print("Vyhrál jsi! Konec hry.")
        break
    else:
        print("Prohrál jsi! Konec hry.")
        break