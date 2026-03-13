# Calculadora Simples

num1 = int(input("digite o primeiro número: "))
num2 = int(input("digite o segundo número: "))
operação = input("digite a operação: ")

match operação:
    case "+":
        res = num1 + num2
    case "-":
        res = num1 + num2
    case "*":
        res = num1 + num2
    case "/":
        res = num1 + num2

print(f"Resultado é igual a {res}")