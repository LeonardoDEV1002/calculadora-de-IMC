from abc import ABC, abstractmethod


# =========================
# EXCEÇÃO PERSONALIZADA
# =========================
class InvalidDataError(Exception):
    pass


# =========================
# INTERFACE (ABC)
# =========================
class IMCavel(ABC):

    @abstractmethod
    def calcular_imc(self):
        pass

    @abstractmethod
    def classificar_imc(self):
        pass


# =========================
# CLASSE ABSTRATA
# =========================
class PessoaBase(IMCavel, ABC):

    def __init__(self, nome, idade, peso, altura):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura


# =========================
# CLASSE PESSOA (ENCAPSULAMENTO)
# =========================
class Pessoa(PessoaBase):

    def __init__(self, nome, idade, peso, altura):
        self._nome = None
        self._idade = None
        self._peso = None
        self._altura = None

        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura

    # --------- ENCAPSULAMENTO ---------
    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor:
            raise InvalidDataError("Nome inválido.")
        self._nome = valor

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if valor < 0:
            raise InvalidDataError("Idade inválida.")
        self._idade = valor

    @property
    def peso(self):
        return self._peso

    @peso.setter
    def peso(self, valor):
        if valor <= 0:
            raise InvalidDataError("Peso inválido.")
        self._peso = valor

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if valor <= 0:
            raise InvalidDataError("Altura inválida.")
        self._altura = valor

    # --------- MÉTODOS IMC ---------
    def calcular_imc(self):
        return self.peso / (self.altura ** 2)

    def classificar_imc(self):
        imc = self.calcular_imc()

        if imc < 18.5:
            return "Abaixo do peso"
        elif imc < 25:
            return "Peso normal"
        elif imc < 30:
            return "Sobrepeso"
        elif imc < 35:
            return "Obesidade Grau I"
        elif imc < 40:
            return "Obesidade Grau II"
        else:
            return "Obesidade Grau III"


# =========================
# POLIMORFISMO (SUBCLASSE)
# =========================
class Atleta(Pessoa):

    def classificar_imc(self):
        return "Atleta - IMC pode não refletir composição corporal real"


# =========================
# COMPOSIÇÃO (HISTÓRICO)
# =========================
class Historico:

    def __init__(self):
        self._dados = []

    def adicionar(self, texto):
        self._dados.append(texto)

    # --------- RECURSÃO ---------
    def listar_recursivo(self, index=0):
        if index >= len(self._dados):
            return
        print(self._dados[index])
        self.listar_recursivo(index + 1)


# =========================
# FUNÇÕES AUXILIARES
# =========================
def cadastrar_pessoa():
    try:
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        peso = float(input("Peso: "))
        altura = float(input("Altura: "))

        return Pessoa(nome, idade, peso, altura)

    except (ValueError, InvalidDataError) as e:
        print("Erro ao cadastrar:", e)
        return None


def cadastrar_atleta():
    try:
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        peso = float(input("Peso: "))
        altura = float(input("Altura: "))

        return Atleta(nome, idade, peso, altura)

    except (ValueError, InvalidDataError) as e:
        print("Erro ao cadastrar:", e)
        return None


# =========================
# MENU PRINCIPAL (CLI)
# =========================
def menu():
    pessoas = []
    historico = Historico()

    while True:
        print("\n===== SISTEMA IMC =====")
        print("1 - Cadastrar Pessoa")
        print("2 - Cadastrar Atleta")
        print("3 - Calcular IMC")
        print("4 - Ver Histórico")
        print("5 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            p = cadastrar_pessoa()
            if p:
                pessoas.append(p)
                print("Pessoa cadastrada!")

        elif opcao == "2":
            a = cadastrar_atleta()
            if a:
                pessoas.append(a)
                print("Atleta cadastrado!")

        elif opcao == "3":
            if not pessoas:
                print("Nenhum cadastrado.")
                continue

            for i, p in enumerate(pessoas):
                print(f"{i} - {p.nome}")

            try:
                i = int(input("Escolha: "))
                p = pessoas[i]

                imc = p.calcular_imc()
                classif = p.classificar_imc()

                print(f"\nNome: {p.nome}")
                print(f"IMC: {imc:.2f}")
                print(f"Classificação: {classif}")

                historico.adicionar(
                    f"{p.nome} - IMC: {imc:.2f} - {classif}"
                )

            except (ValueError, IndexError):
                print("Seleção inválida.")

        elif opcao == "4":
            print("\n===== HISTÓRICO =====")
            historico.listar_recursivo()

        elif opcao == "5":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")


# =========================
# EXECUÇÃO
# =========================
if __name__ == "__main__":
    menu()