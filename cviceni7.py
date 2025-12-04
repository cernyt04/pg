class
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def __str__(self):
        return f"Osoba(jmeno={self.jmeno}, vek={self.vek})
        
class Student(Osoba):
    def __init__(self, jmeno, vek, student_id):
        super().__init__(jmeno, vek)
        self.student_id = student_id

    def __str__(self):
        return f"Student(jmeno={self.jmeno}, vek={self.vek}, student_id={self.student_id})"
    
if __name__ == "__main__":
    student1 = Student("Alice, 19, 2")
    student2 = Student("Bob", 21)
    print(student1)
    print(student2)

    ucitel = Ucitel("Karel" , 40)
    print(ucitel)