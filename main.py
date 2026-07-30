#criação da minha classe
class Category:
    def __init__ (self, nome):
        self.nome = nome
        self.ledger = []

    def deposit(self, valor, descricao = ''):
        deposito = {"amount":valor, "description":descricao}
        self.ledger.append(deposito)
        
    def withdraw(self, valor, descricao = ''):
        if self.check_funds(valor):
            retirada = {"amount":-valor, "description":descricao}
            self.ledger.append(retirada)
            return True
        return False

    def get_balance(self):
        saldo = 0
        for soma in self.ledger:
            saldo += soma["amount"]
        return saldo
            
    def transfer(self, valor, destino):
        self.check_funds(valor)
        if self.withdraw(valor, f'Transfer to {destino.nome}'):
            destino.deposit(valor, f'Transfer from {self.nome}')
            return True
        return False
        
    def check_funds(self,valor):
        if valor > self.get_balance():
            return False
        return True

    def __str__ (self):
        
        texto = self.nome.center(30, '*') + '\n'
        for valores in self.ledger:
            texto += f'{valores["description"][:23]:<23}{valores["amount"]:>7.2f}\n'
        texto += f"Total: {self.get_balance():.2f}"
        return texto

def create_spend_chart(categories):
    # Guarda os gastos de cada categoria
    gastos = []

    for categoria in categories:
        gasto_categoria = 0

        for transacao in categoria.ledger:
            if transacao["amount"] < 0:
                gasto_categoria += abs(transacao["amount"])

        gastos.append(gasto_categoria)

    # Calcula o total gasto em todas as categorias
    total_gasto = sum(gastos)

    # Calcula as porcentagens
    porcentagens = []

    for gasto in gastos:
        porcentagem = int((gasto / total_gasto) * 100)
        porcentagem = porcentagem // 10 * 10
        porcentagens.append(porcentagem)

    # Cria o título
    grafico = "Percentage spent by category\n"

    # Cria as barras de 100 até 0
    for nivel in range(100, -1, -10):
        grafico += f"{nivel:>3}| "

        for porcentagem in porcentagens:
            if porcentagem >= nivel:
                grafico += "o  "
            else:
                grafico += "   "

        grafico += "\n"

    # Linha horizontal
    grafico += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    # Nomes das categorias na vertical
    maior_nome = 0

    for categoria in categories:
        if len(categoria.nome) > maior_nome:
            maior_nome = len(categoria.nome)

    for i in range(maior_nome):
        grafico += "     "

        for categoria in categories:
            if i < len(categoria.nome):
                grafico += categoria.nome[i] + "  "
            else:
                grafico += "   "

        if i != maior_nome - 1:
            grafico += "\n"

    return grafico
