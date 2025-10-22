from abc import ABC, abstractmethod
class Node(ABC):
    @abstractmethod
    def render(self)-> str: pass
    
class Text(Node):
    def __init__(self, text:str):
        self.text = text
    def render(self)->str: return self.text  
    
class Group(Node):
    def __init__(self, *children: Node):
        self.children = list(children) 
    def render(self)-> str:
        return "".join(n.render() for n in self.children) 
    
doc: Node = Group(Text("Hello "), Group(Text("World"), Text("!!!"))) 
print(doc.render())          