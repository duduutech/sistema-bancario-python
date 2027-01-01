import functions
from decimal import Decimal

conta = {
    "saldo" : Decimal("0.00"),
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
           functions.deposito(conta)
        elif opcao_escolhida == 2:
           functions.saque(conta)
        elif opcao_escolhida == 3:
            functions.extrato(conta)
        else:
            print("Saindo do Aplicativo")
            print(30 * ("="))
            break
    except (ValueError):
        print("=" * 30)
        print("Digite apenas numeros")
        print("=" * 30)