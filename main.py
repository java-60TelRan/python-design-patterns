from dataclasses import dataclass
@dataclass(frozen=True)
class Report:
    title: str
    body: str
    footer: str
    
class ReportBuilder:
    def __init__(self):
        self.tl=''; self.bd='' ; self.ft='' 
    def title(self,tl: str) : 
        self.tl = tl
        return self
    def body(self, bd: str) :
        self.bd = bd
        return self
    def footer(self, ft: str):
        self.ft = ft
        return self
    def build(self):
        return Report(self.tl, self.bd, self.ft)
    
report: Report = ReportBuilder().title("Title").footer("Footer").body("kuku").build()
    
print(report)    