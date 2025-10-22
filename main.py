from abc import ABC, abstractmethod
class LegacyLogger(ABC):
    @abstractmethod
    def print_message(message: str): pass

class RegularPrint(LegacyLogger):
     def print_message(self, message: str): print(message) 
      
class Logger(ABC):
    @abstractmethod
    def info(message: str): pass

class AdapterLogger(Logger):
    def __init__(self, legacyLogger: LegacyLogger):
        self.legacyLogger = legacyLogger
    def info(self, message: str): 
        self.legacyLogger.print_message(message)    
        
logger: Logger = AdapterLogger(RegularPrint()) 
logger.info("kuku")        