import random

tajne_cislo = random.randint(1, 50)
pokusy = 0

print("Myslím si číslo od 1 do 50. Zkus ho uhodnout!")

while True:
    tip = int(input("Tvůj tip: "))
    pokusy += 1

    if tip < tajne_cislo:
        print("Moc malé, zkus větší číslo.")
    elif tip > tajne_cislo:
        print("Moc velké, zkus menší číslo.")
    else:
        print(f"Přesně! Uhodl/a jsi to na {pokusy}. pokus.")
        break