def extrato(conta):
    print(30 * ("="))
    print("--- EXTRATO ---\n")
    if len(conta["extrato"]) == 0:
        print("Nenhuma movimentação realizada.")
        print(30 * ("="))
    else:
        for tipo, valor in conta["extrato"]:
            print(f"{tipo}: R$ {valor:.2f}")
    print(f"Saldo atual: R$ {conta['saldo']:.2f}")
    print(30 * ("="))

def saque(conta):
    try:
        print(30 * ("="))
        print("--- Saque ---\n")
        valor_desejado = float(input("Digite o valor que deseja sacar: "))

        if valor_desejado <= 0:
            print("Digite um valor valido")
            print(30 * ("="))
        elif valor_desejado > conta["saldo"]:
            print("Saldo Insuficiente")
            print(30 * ("="))
        else:
            conta["saldo"] -= valor_desejado
            conta["extrato"].append(("saque", valor_desejado))
            print('Saque realizado com sucesso!')
            print(f"Saldo atual: R$ {conta['saldo']:.2f}")
            print(30 * ("="))
    except ValueError:
        print("Digite apenas numeros")
        print(30 * ("="))

def deposito(conta):
    try:
        print(30 * ("="))
        print("--- Deposito ---\n")
        entrada_valor = float(input("Digite o valor de deseja depositar: "))
        if entrada_valor > 0:
            conta["saldo"] += entrada_valor
            conta["extrato"].append(("deposito", entrada_valor))
            print(f"Valor depositado: {entrada_valor}")
            print(30 * ("="))
            print(f"Saldo atual: R$ {conta['saldo']:.2f}")
            print(30 * ("="))

        else:

            print("Valor Invalido")
            print(30 * ("="))
    except ValueError:
        print("Digite apenas numeros.")

conta = {
    "saldo" : 0.0,
    "extrato" : []
}



while True:
    try:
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
            deposito(conta)
        elif opcao_escolhida == 2:
           saque(conta)
        elif opcao_escolhida == 3:
            extrato(conta)
        else:
            print("Saindo do Aplicativo")
            print(30 * ("="))
            break
    except ValueError:
        print("Digite apenas numeros")