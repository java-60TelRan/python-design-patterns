from dataclasses import dataclass
from abc import ABC, abstractmethod
'''
Proxy pattern: interface Company with getEmployees allowing
writing the same code for data on local comp and remote comp (class CompanyNetworkProxy)
Bridge pattern: The same CompanyNetworkProxy with no code line update may work with different 
Network protocols
'''
@dataclass(frozen=True)
class Employee:
    id: int
    name: str
    
class Company(ABC) :
    @abstractmethod
    def getEmployees(self) -> list[Employee]: pass 
    
class CompanyList(Company):
    def __init__(self, employees: list[Employee]):
        self.employees = employees    
    def getEmployees(self) -> list[Employee]: return self.employees  
class NetworkProtocol(ABC) :
    @abstractmethod
    def send_receive(**parameters)->list[Employee]: pass   
        
class HttpProtocol(NetworkProtocol) :
     def send_receive(**parameters)->list[Employee]: 
         '''Sending request under HTTP protocol
            receiving response as JSON
            parsing JSON to list of Employees
            
         ''' 
         return []
     
class CompanyNetworkProxy(Company):
    def __init__(self, protocol: NetworkProtocol):
        self.protocol = protocol 
    def getEmployees(self)-> list[Employee]:
        return self.protocol.send_receive("http://employees_server/empoyees")     
           