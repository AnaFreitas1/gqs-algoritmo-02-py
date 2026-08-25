def calculadora():
    print("========================================")
    print("           CALCULADORA BÁSICA           ")
    print("========================================\n")

    num1 = float(input("Digite o primeiro número: "))

    print("\nEscolha a operação:")
    print(" + : Adição")
    print(" - : Subtração")
    print(" * : Multiplicação")
    print(" / : Divisão")
    operacao = input("Digite a operação (+, -, *, /): ").strip()

    num2 = float(input("\nDigite o segundo número: "))

    if operacao == "+":
        resultado = num1 + num2
        print(f"\nResultado: {num1} + {num2} = {resultado}")
    elif operacao == "-":
        resultado = num1 - num2
        print(f"\nResultado: {num1} - {num2} = {resultado}")
    elif operacao == "*":
        resultado = num1 * num2
        print(f"\nResultado: {num1} * {num2} = {resultado}")
    elif operacao == "/":
        if num2 != 0:
            resultado = num1 / num2
            print(f"\nResultado: {num1} / {num2} = {resultado}")
        else:
            print("\n[Erro]: Não é possível dividir por zero!")
    else:
        print("\n[Erro]: Operação inválida!")

if __name__ == "__main__":
    calculadora()