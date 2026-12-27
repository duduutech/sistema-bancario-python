'''
Entradas
Entrada de dinheiro para saber qual opcao escolher
Digitar um numero para escolher uma opcao desejada

Processamento
Dados na Conta
Depositar - dinheiro para realizar o deposito, caso contrario não realizar a ação.
Se realizado a ação com sucesso mostrar no extrato o dinheiro que foi deposito como fator positivo
Sacar - Se nao tiver dinheiro, nao realizar saque.
Se tiver dinheiro realizar saque e atualizar no extrato subtraindo o que foi retirado e atualizar quanto sobrou
Extrato
Guarda todo o historico de saque e deposito na conta, coforme as açoes acontecçam

Saida
Deposito == true - aparecer na tela que depositado e atualizar o valor.
Saque ==
3 -extrato -- mostrar o extrato atualizado de acordo com a ação feita
0 - sair -- sair do programa
'''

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
        print("teste deposito")
    elif opcao_escolhida == 2:
        print("teste saque")
    elif opcao_escolhida == 3:
        print("teste extrato")
    else:
        print("Saindo do Aplicativo")
        break
