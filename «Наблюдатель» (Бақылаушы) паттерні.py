# 1. Бақылаушы интерфейсі
from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, rate):
        pass

# 2. Субъект (Валюта биржасы)
class CurrencyExchange:
    def __init__(self):
        self._observers = []
        self._rate = 0

    def register(self, observer: Observer):
        self._observers.append(observer)

    def remove(self, observer: Observer):
        self._observers.remove(observer)

    def set_rate(self, rate):
        print(f"\nБиржа: Доллар бағамы өзгерді: {rate} тг")
        self._rate = rate
        self._notify_all()

    def _notify_all(self):
        for observer in self._observers:
            observer.update(self._rate)

# 3. Нақты бақылаушылар
class MobileApp(Observer):
    def update(self, rate):
        print(f"[App] Хабарлама: Жаңа бағам - {rate} тг")

class TradingBot(Observer):
    def update(self, rate):
        if rate < 450:
            print(f"[Bot] Бағам арзан ({rate}), сатып алуды бастаймын!")
        else:
            print(f"[Bot] Бағам қымбат ({rate}), күте тұрамыз.")

# Тест
exchange = CurrencyExchange()
app = MobileApp()
bot = TradingBot()

exchange.register(app)
exchange.register(bot)

exchange.set_rate(445) # Бот сатып алады