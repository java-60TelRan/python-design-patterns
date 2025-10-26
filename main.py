from dataclasses import dataclass, field


@dataclass(frozen=True)
class Employee:
    id: int
    name: str = field(hash=False)
    
class EmployeeRepo:
    def __init__(self) :
        self.repo: dict[int, Employee] = {}
    def getEmployee(self, **empl) :
        res: Employee = self.repo.get(empl['id']) 
        if not res:
            res = Employee(empl['id'], empl['name']) # in real FlyWeight here should be getting employee data from DB
            self.repo[empl['id']] = res 
        return res
    
repo = EmployeeRepo()
empl: Employee = repo.getEmployee(id=123, name="Vasya") 
empl1: Employee = repo.getEmployee(id=123, name="unknown")  
print (empl is empl1) 
   
