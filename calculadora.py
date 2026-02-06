#CALCULADORA PROJETO

while True:

    print("Escolha a operação: ")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")
    operacao = input("Digite a operação desejada:")

    if operacao == "5":
        print("Saindo...")
        break

    numero1= float(input("Digite o primeiro número: "))
    numero2= float(input("Digite o segundo número: "))

    if operacao == "1":
        resultado = numero1 + numero2
        print(f"O resultado da soma é igual a {resultado}")

    elif operacao == "2":
        resultado = numero1 - numero2
        print(f"O resultado da subtração é igual a {resultado}")

    elif operacao == "3":
        resultado = numero1 * numero2
        print(f"O resultado da multiplicação é igual a {resultado}") 

    elif operacao == "4":
        if numero2 == 0:
            print("Não é possível dividir por Zero")

        else:    
            resultado = numero1 / numero2
            print(f"O resultado da divisão é igual a {resultado}")

    else:
        print("Opção inválida!")

