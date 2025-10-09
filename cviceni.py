
def cislo_mensi_nez_3(hodnota):
    if hodnota < 3:
        print(f"Hodnota je {hodnota} je mensi nez 3")
    elif hodnota == 3:
        print(f"Hodnota je {hodnota} je rovna 3")
    else:
        print(f"Hodnota je {hodnota} je vetsi nez 3")


if __name__ == "__main__":

    cislo = input("Zadej cislo: ")
    cislo = int(cislo)
    print("Zadane cislo je:", cislo)

    cislo_mensi_nez_3(cislo)
    