class uzivatel:
    def __init__(self, jmeno, telefon, email):
        self.jmeno = jmeno
        self.telefon = telefon
        self.email = email

    def __str__(self):
        return f"Uzivatel(jmeno={self.jmeno}, telefon={self.telefon}, email={self.email})"
    
    @property
    def jmeno(self):
        return self._jmeno

    @jmeno.setter
    def jmeno(self, hodnota):
        self._jmeno = hodnota
    
    @property
    def telefon(self):
        return self._telefon
    
    @telefon.setter
    def telefon(self, hodnota):
        if len(hodnota) != 13 or hodnota[0] != "+" or not hodnota[1:].isnumeric():
            raise Exception(f"Chybny format telefonu: {hodnota}")
        self._telefon = hodnota

if __name__ == "__main__":
    u = uzivatel("Jan", "+420123456789", "jankriz@email.cz")
    print(u)

    u.telefon = "+420123456789"
    print(u)

    u.email = "jankriz@email.cz"
    print(u)

    text = "jankriz@email.cz"
    "@" in text
    text.endswith(".cz")
    text.isalnum()
    text.replace(".cz", "")