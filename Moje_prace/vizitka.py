# vizitka
jmeno = input("Zadejte své jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip().upper()

cele_jmeno_velke = f"{jmeno.upper()} {prijmeni.upper()}"
login = f"{jmeno.lower()}.{prijmeni.lower()}"
email = f"{login}@123456.cz"
pocet_pismen = len(jmeno) + len(prijmeni)

# Vykreslení vizitky
cara = "-" * 40
print("\n" + cara)
print(f"{'SKOLNI VIZITKA':^40}")
print (cara)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno_velke}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Login:':<20}{login}")
print(f"{'Email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)