# Inicializa a variável de controle
continuar = "s"

# Enquanto  o usuario desejar continuar
while continuar == "s":

    print("=== CALCULADORA ===")

    # Exibir as opções do menu
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    # Receber a operação escolhida
    opcao = int(input("Escolha uma operação: "))

    # Receber os dois números
    numero1 = float(input("Digite o primeioro número: "))
    numero2 = float(input("Digite o segundo número: "))

    if opcao == 1:
        resultado = numero1 + numero2
        print("Resultado: " + str(resultado))

    elif opcao == 2:
        resultado = numero1 - numero2
        print("Resultado: " + str(resultado))

    elif opcao == 3:
        resultado = numero1 * numero2
        print("Resultado: " + str(resultado))

    elif opcao == 4:
        if numero2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            print("Resultado: " + str(resultado))

    else:
    
        print("Operação inválida.")

    # Perguntar se deseja realizar outra operação
    continuar = input("Deseja realizar outra operação? (s/n): ").strip().lower()

# Encerrar a calculadora
print("Calculadora encerrada.")
