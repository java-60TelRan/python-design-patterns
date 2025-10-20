class Borg:
    _shared = {}
    def __init__(self):
        self.__dict__ = Borg._shared
        
class Config(Borg) :
    pass

c1:Config = Config()
c2:Config = Config()  

c1.environment = "PRODUCTION"
print(c2.environment) 
print("id of c1",id(c1))
print("id of c2",id(c2))
c3 = c1
print("id of c3",id(c3))

     