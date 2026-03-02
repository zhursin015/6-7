from abc import ABC, abstractmethod

# 1. Стратегия интерфейсі
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# 2. Нақты стратегиялар
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Банк картасымен {amount} тг төленді.")

class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"PayPal арқылы {amount} тг төленді.")

class CryptoPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Криптовалютамен {amount} тг төленді.")

# 3. Контекст
class PaymentContext:
    def __init__(self):
        self._strategy = None

    def set_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def execute_payment(self, amount):
        if self._strategy:
            self._strategy.pay(amount)
        else:
            print("Төлем әдісі таңдалмады!")

# Тест
context = PaymentContext()
context.set_strategy(CryptoPayment())
context.execute_payment(5000)