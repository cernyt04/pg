def vrat_treti(seznam):
    if len(seznam) >= 3:
        return seznam[2]
    else:
        return None
    
def prumer(cisla):
    #vrati soucet hodnot v promenne cisla vydeleny jejich poctem 
    return sum(cisla) / len(cisla)


def naformatuj_text(student):
    jmeno = student["jmeno"]
    prijmeni = student["prijmeni"]
    vek = student["vek"]
    prumer_znamek = prumer(student["znamky"])
    prumer_znamek = round(prumer_znamek, 2)
    return f"Student {jmeno} {prijmeni} je ve veku {vek} let a jeho prumer znamek je {prumer_znamek}."



if __name__ == "__main__":
    #vytvoření seznamu
    seznam = [12, 50, 1, 3, 5]
    #vezmeme 3. prvek a vynásobíme ho 3
    seznam[3] *= 3
    #na konec přidáme 100
    seznam.append(100)
    #seznam setřídíme a otočíme pořadí prvků
    seznam.sort()
    seznam.reverse()

    student = {
        "jmeno": "Petr",
        "prijmeni": "Novak",
        "vek": 22,
        "znamky": [1, 2, 1, 3, 1, 2, 1]
    }
    student["vek"] += 1
    print(student["znamky"][4])
    
    

