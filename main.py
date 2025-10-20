from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount: int)-> None: pass

class PaypalPayment(Payment):
    def pay(self, amount:int)->None:
        print(f"PayPal charge with amount {amount}")
        

class CardPayment(Payment):
    def pay(self, amount:int)->None:
        print(f"Card charge with amount {amount}")


class Risk(ABC):
    @abstractmethod
    def score(self)->float: pass
    
class PayPalRisk(Risk):
    def score(self)->float:
        return 0.02
    
class CardRisk(Risk) :
    def score(self)->float:
        return 0.035
    
    
class PaymentFactory(ABC):
    @abstractmethod
    def payment(self)->Payment: pass
    @abstractmethod
    def risk(self)->Risk: pass
    
class PayPalFactory(PaymentFactory) :
    def payment(self) -> Payment:
        return PaypalPayment()
    def risk(self) -> Risk:
        return PayPalRisk()
    
class CardFactory(PaymentFactory) :
    def payment(self) -> Payment:
        return CardPayment()
    def risk(self) -> Risk:
        return CardRisk()    
    

def checkout(factory: PaymentFactory, amount:int)->None:
    risk: Risk = factory.risk()
    score: float = risk.score() 
    if amount > 500  and score > 0.03:
        raise ValueError(f"Too high risk ({score}) for amount {amount}")
    payment: Payment = factory.payment();
    payment.pay(amount)
    
checkout(CardFactory(), 400)    
        
           

