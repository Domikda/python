jmeno = input("Zadejte své jméno: ").strip()
email = input("Zadejte svůj e-mail: ").strip()
heslo = input("Zadejte své heslo: ").strip()

if not jmeno:
    print("Neplatná registrace. Jméno nesmí být prázdné.")
elif " " in jmeno:
    print("Neplatná registrace. Jméno nesmí obsahovat mezery.")
elif "@" not in email or "." not in email:
    print("Neplatná registrace. E-mail musí obsahovat '@' a '.'")
elif (delka_hesla := len(heslo)) < 8:
    print(f"Neplatná registrace. Heslo musí mít alespoň 8 znaků, aktuálně má {delka_hesla}.")
elif jmeno.lower() in heslo.lower():
    print("Neplatná registrace. Heslo nesmí obsahovat jméno.")
else:
    print("n\ Registrace byla úspěšná.")