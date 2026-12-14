cislo_1 = float(input("Zadejte první číslo: "))
cislo_2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operaci (+, -, *, /, %): ").strip()

match operace:
    case "+" | "plus":
        print(f"\nVáš výsledek: {cislo_1 + cislo_2}")
    case "-" | "minus":
        print(f"\nVáš výsledek: {cislo_1 - cislo_2}")
    case "*" | "krat":
        print(f"\nVáš výsledek: {cislo_1 * cislo_2}")
    case "/" | "deleno":
        if cislo_2 == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            print(f"\nVáš výsledek: {cislo_1 / cislo_2}")
    case "%" | "modulo":
        if cislo_2 == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            print(f"\nVáš výsledek: {cislo_1 % cislo_2}")
    case _:
        print("Neplatná operace.")
