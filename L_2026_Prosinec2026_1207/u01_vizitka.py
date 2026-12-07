jmeno = input("Zadejte své jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip()

cele_jmeno_velke = f"{jmeno.upper()} {prijmeni.upper()}"
login = f"{jmeno.lower()}.{prijmeni.lower()}"
trida = trida.upper()
email = f"{jmeno.lower()}.{prijmeni.lower()}@skola.cz"


cara = "=" * 40
print("\n" + cara)
print(f"{'SKOLNI VIZITKA':^40}")
print(cara)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno_velke}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Login:':<20}{login}")
print(f"{'Email:':<20}{email}")
pocet_pismen = len(jmeno) + len(prijmeni)
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)