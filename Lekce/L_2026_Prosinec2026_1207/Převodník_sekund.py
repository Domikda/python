cas_sekundy = input("Zadejte čas v sekundách: ")

jedna_hodina = 3600
jedna_minuta = 60
jedna_sekunda = 1

print(f"{cas_sekundy} sekund odpovídá: {int(cas_sekundy) // jedna_hodina} hod, {(int(cas_sekundy) % jedna_hodina) // jedna_minuta} min a {(int(cas_sekundy) % jedna_hodina) % jedna_minuta} s")
print(f" Digitální formát času: {int(cas_sekundy) // jedna_hodina:02d}:{(int(cas_sekundy) % jedna_hodina) // jedna_minuta:02d}:{(int(cas_sekundy) % jedna_hodina) % jedna_minuta:02d}")