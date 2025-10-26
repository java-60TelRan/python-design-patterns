from dataclasses import dataclass
from typing import Callable


@dataclass
class Employee: 
    id: int
    name: str
    basic_salary: int
    payStrategy: "PayStrategy"
    
@dataclass   
class EmployeePayment:
    wage: int
    hours: int
    commission: float
    sales: int  
      
PayStrategy = Callable[[Employee, EmployeePayment], int]
def salaried(e: Employee, _: EmployeePayment) -> int:
    return  e.basic_salary

def hours(e: Employee, payment: EmployeePayment)-> int:
    return e.basic_salary + payment.hours * payment.wage 

def commissions(e: Employee, payment: EmployeePayment) -> int:
    return hours(e, payment) + int(payment.commission * payment.sales)

payment: EmployeePayment = EmployeePayment(100, 20, 0.01, 10000)
employee = Employee(123, "Vasya", 10000, payStrategy=salaried)
employee.payStrategy = commissions
print(employee.payStrategy(employee, payment))