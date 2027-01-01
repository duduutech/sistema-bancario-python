# Mini-Core Bancário (CLI)

Simulação de um núcleo bancário em linha de comando (CLI) desenvolvida em **Python**, com foco em regras de negócio financeiras, precisão monetária, tratamento de erros e persistência local de dados.

> **Status do projeto:** v1 (CLI com persistência em JSON) — projeto pessoal.

---

## Funcionalidades (v1)

- **Depósito:** valida valores positivos e atualiza o saldo e o extrato.
- **Saque:** valida valores positivos e impede saques acima do saldo disponível.
- **Extrato:** exibe o histórico de movimentações realizadas e o saldo atual.
- **Persistência em JSON:** salva e carrega automaticamente o saldo e o extrato em `conta.json`, mantendo os dados entre execuções.

---

## Decisões Técnicas

- **Precisão monetária com `Decimal`:** valores financeiros são manipulados como `Decimal` em memória para evitar imprecisões de ponto flutuante (`float`). Na gravação em JSON, os valores são convertidos para `str` e reconvertidos para `Decimal` na leitura.
- **Modularização:**
  - `main.py`: responsável pela interface no terminal (menu e controle do loop principal).
  - `functions.py`: concentra as regras de negócio (`deposito`, `saque`, `extrato`), validações e persistência (`carregar_conta`, `salvar_contas`).
- **Tratamento de exceções:**
  - `ValueError` para entradas inválidas no menu principal.
  - `(ValueError, InvalidOperation)` nas operações de depósito e saque.
  - `FileNotFoundError` na inicialização, criando uma conta zerada caso o `conta.json` ainda não exista.

---

## Estrutura do Projeto

```text
mini-core-bancario/
├── main.py         # Interface CLI e fluxo do menu
├── functions.py    # Regras de negócio e persistência em JSON
└── README.md
```

---

## Como Executar

1. Clone o repositório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
   cd mini-core-bancario
   ```
2. Execute o programa:
   ```bash
   python main.py
   ```
*(Requer Python 3.x — utiliza apenas módulos nativos: `decimal` e `json`.)*

---

## Roadmap Futuro

- [ ] Adicionar `.gitignore` para remover arquivos locais (`__pycache__/`, `.idea/`, `conta.json`) do versionamento.
- [ ] Suporte a múltiplas contas e transferências.
- [ ] Refatoração para **POO** (classes `Conta`, `Transacao`).
- [ ] Testes automatizados com **pytest**.
- [ ] Migração da persistência para **PostgreSQL** (com transações ACID).
- [ ] Exposição como API REST com **FastAPI** e autenticação **JWT**.
- [ ] Evoluções futuras: **Redis**, mensageria com filas **FIFO**, **Docker** e **Terraform**.