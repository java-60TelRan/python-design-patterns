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

FACTORY:dict[str, Payment] = {
    "paypal": PaypalPayment,
    "card": CardPayment
} 
def createPayment(type: str):
    try:
        return FACTORY[type]() 
    except KeyError:
        raise ValueError (f"{type} wrong payment type")      

payment: Payment = createPayment("cardd")
payment.pay(100)