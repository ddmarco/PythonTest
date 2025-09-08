# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
Create class Person
Initialize the class with first_name,last_name
Create a member function "Name" that returns the Full name of the person
Type of first_name - str
Type of last_name - str
'''


class Person:
    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

    def Name(self):
        return f"{self.first_name} {self.last_name}"


'''
Create another class Student that inherits the proporties of class Person
Initialize the class variable "count" with value 0
Initialize the class with fist_name,last_name,rollno,mark1,mark2
class variable count should have the number of students
Create a member function "GetStudent" that returns the fullname,rollno,total marks seperated by commas
Type of first_name - str
Type of last_name -str
Type of rollno - int
Type of mark1 - int
Type of mark2 - int
'''


class Student(Person):
    # Variable de clase para contar el número de estudiantes
    count = 0

    def __init__(self, first_name: str, last_name: str, rollno: int, mark1: int, mark2: int):
        # Inicializa la clase base (Person)
        super().__init__(first_name, last_name)

        # Inicializa los atributos específicos de la clase Student
        self.rollno = rollno
        self.mark1 = mark1
        self.mark2 = mark2

        # Incrementa el contador de estudiantes
        Student.count += 1

    def GetStudent(self):
        # Calcula el total de las notas
        total_marks = self.mark1 + self.mark2
        # Retorna el nombre completo, rollno y el total de las notas
        return f"{self.Name()},{self.rollno},{total_marks}"


'''
Create another class Staff that inherits the proporties of class Person
Initialize the class variable "count" with value 0
Initialize the class with fist_name,last_name,staffnum
class variable count should have the number of staffs
Create a member function "GetStaff" that returns the fullname and staffnumber seperated by comma
Type of first_name - str
Type of last_name -str
Type of staffnum - int
'''


class Staff(Person):
    # Variable de clase para contar el número de staff
    count = 0

    def __init__(self, first_name: str, last_name: str, staffnum: int):
        # Inicializa la clase base (Person)
        super().__init__(first_name, last_name)

        # Inicializa los atributos específicos de la clase Staff
        self.staffnum = staffnum

        # Incrementa el contador de staff
        Staff.count += 1

    def GetStaff(self):
        # Retorna el nombre completo y el número de staff
        return f"{self.Name()},{self.staffnum}"

'''
Sample Input:
[["Joseph", "Paul",1, 100,30],["Mathew","John",2,100,0]]
[["Abin", "Joy", 1832],["Liza","Clare",1003]]
'''