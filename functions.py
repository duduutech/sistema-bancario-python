import json
from decimal import Decimal, InvalidOperation

ARQUIVOS_DADOS = "conta.json"


def salvar_contas(conta):
    dados_para_salvar = {
        "saldo": str(conta["saldo"]),
        "extrato": [[tipo, str(valor)] for tipo, valor in conta["extrato"]]
    }
    with open(ARQUIVOS_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(dados_para_salvar, arquivo, indent=4)


def carregar_conta():
    try:
        with open(ARQUIVOS_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return {
                "saldo": Decimal(dados["saldo"]),
                "extrato": [(tipo, Decimal(valor)) for tipo, valor in dados["extrato"]]
            }
    except FileNotFoundError:
        return {
            "saldo": Decimal("0.00"),
            "extrato": []
        }

def extrato(conta):
    print(30 * ("="))
    print("--- EXTRATO ---\n")
    if len(conta["extrato"]) == 0:
        print("Nenhuma movimentação realizada.")
        print(30 * ("="))
    else:
        for tipo, valor in conta["extrato"]:
            print(f"{tipo} - R$ {valor:.2f}")
    print(f"Saldo atual: R$ {conta['saldo']:.2f}")
    print(30 * ("="))


def saque(conta):
    try:
        print(30 * ("="))
        print("--- Saque ---\n")
        valor_desejado = Decimal(input("Digite o valor que deseja sacar: "))

        if valor_desejado <= 0:
            print("Digite um valor valido")
            print(30 * ("="))
        elif valor_desejado > conta["saldo"]:
            print("Saldo Insuficiente")
            print(30 * ("="))
        else:
            conta["saldo"] -= valor_desejado
            conta["extrato"].append(("saque", valor_desejado))
            salvar_contas(conta)
            print('Saque realizado com sucesso!')
            print(f"Saldo atual: R$ {conta['saldo']:.2f}")
            print(30 * ("="))
    except (ValueError, InvalidOperation):
        print("Digite apenas numeros")
        print(30 * ("="))


def deposito(conta):
    try:
        print(30 * ("="))
        print("--- Deposito ---\n")
        entrada_valor = Decimal(input("Digite o valor de deseja depositar: "))
        if entrada_valor > 0:
            conta["saldo"] += entrada_valor
            conta["extrato"].append(("deposito", entrada_valor))
            salvar_contas(conta)
            print(f"Valor depositado: {entrada_valor}")
            print(30 * ("="))
            print(f"Saldo atual: R$ {conta['saldo']:.2f}")
            print(30 * ("="))

        else:

            print("Valor Invalido")
            print(30 * ("="))
    except (ValueError, InvalidOperation):
        print("Digite apenas numeros.")