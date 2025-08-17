class Employee (object):
    def __init__ (self, idnumber, fullname):
        self.idnumber = idnumber
        self.fullname = fullname
    def display (self):
        return f"ID: {self.idnumber}, Name: {self.fullname}"
class Manager (Employee):
    def __init__ (self,idnumber,fullname,salary,jobtitle):
        super().__init__(idnumber, fullname)
        self.salary = salary
        self.jobtitle = jobtitle
    def show (self):
        return f"Salary: {self.salary}, Job Title: {self.jobtitle}"
a = (Manager(1234, "John Doe", 75000, "Project Manager"))
print (a.display())
print (a.show())

