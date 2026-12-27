
conta = {
    "saldo" : 0.0,
    "extrato" : []
}

while True:
    print("""
    1 - Deposito
    2 - Saque
    3 - Extrato
    0 - Sair
    """)
    opcao_escolhida = int(input("Digite um opção: "))


    if opcao_escolhida < 0 or opcao_escolhida > 3:
        print("\nOpção Invalida")
        print("Digite um valor valido")
    elif opcao_escolhida == 1:
        try:
            entrada_valor = float(input("Digite o valor de deseja depositar: "))
            if entrada_valor > 0:
               conta["saldo"] += entrada_valor
               conta["extrato"].append(("deposito", entrada_valor))

            else:
                print("Valor Invalido")
        except ValueError:
            print("Digite apenas numeros.")

    elif opcao_escolhida == 2:
        try:
            valor_desejado = float(input("Digite o valor que deseja sacar: "))

            if valor_desejado <= 0:
                print("Digite um valor valido")
            elif valor_desejado > conta["saldo"]:
                print("Saldo Insuficiente")
            else:
                conta["saldo"] -= valor_desejado
                conta["extrato"].append(("saque", valor_desejado))
                print('Saque realizado com sucesso!')
        except ValueError:
            print("Digite apenas numeros")
    elif opcao_escolhida == 3:
        print("teste extrato")
    else:
        print("Saindo do Aplicativo")
        break
