class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        pass
    def add(self, a: float, b: float) -> float:
        self..append(a)
    def subtract(self, a: float, b: float) -> float:
        return 0.0
    def multiply(self, a: float, b: float) -> float:
        return 0.0
    def divide(self, a: float, b: float) -> float:
        return 0.0
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        return None

class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator
    def __init__(self):
        pass
    def start(self) -> None:
        return None
    def showMenu(self) -> None:
        return None
    def getNumberInput(self, prompt: str) -> float:
        return None
    def performCalculation(self, choice: str) -> None:
        return None

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

