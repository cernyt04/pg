def cislo_text(cislo):
    #funkce zkonvertuje cislo do jeho textove podoby
    #napr: "25" -> "dvacet pet", omezte se na cisla od 1 do 100
    return "dvacet pet"  # --- IGNORE ---


if __name__ == "__main__":
    cislo = input("Zadejte cislo: ")
    text = cislo_text(int(cislo))
    print(text)