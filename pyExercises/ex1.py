num1 = float(input("Informe o primeiro número: "))
num2 = float(input("Informe o segundo número: "))
operacao = input("Informe a operação que será feita:\n adição(+);\n subtração(-);\n multiplicação(*);\n divisão(/).\n Aviso: digite o sinal da operação escolhida: ")

resultado = None
valido = True


if operacao == "+":
    resultado = num1 + num2
elif operacao == "-":
    resultado = num1 - num2
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "/":

    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Erro: Não é possível fazer divisões por 0")
        valido = False
else:
    print(f"{operacao} não corresponde a nenhuma das opções.")
    valido = False

if valido:
    print(f"Resultado: {num1} {operacao} {num2} = {resultado}")