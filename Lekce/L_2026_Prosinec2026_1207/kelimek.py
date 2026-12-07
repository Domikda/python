levy_kelimek = input("Zadejte obsah levého kelímek: ")
pravy_kelimek = input("Zadejte obsah pravého kelímek: ")

print(f"\nPřed výměnou: {levy_kelimek}, {pravy_kelimek}")

levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek
print(f"Po výměně: {levy_kelimek}, {pravy_kelimek}")
print(f"V levém kelímku je nyní {pravy_kelimek} a v pravém kelímku je nyní {levy_kelimek}")