from pkg.calculator import Calculator

calc = Calculator()
result = calc.evaluate("3 + 7 * 2")
print(result)from pkg.calculator import Calculator

calc = Calculator()
expression = "3 + 7 * 2"
try:
    result = calc.evaluate(expression)
    print(result)
except Exception as e:
    print(e)from pkg.calculator import Calculator

calc = Calculator()
expression = "3 + 7 * 2"
try:
    result = calc.evaluate(expression)
    print(result)
except Exception as e:
    print(e)