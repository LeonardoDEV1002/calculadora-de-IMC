# Sistema de Cálculo de IMC com Programação Orientada a Objetos

## Descrição do Projeto

Este projeto consiste em um sistema em Python para cálculo e classificação do Índice de Massa Corporal (IMC), utilizando conceitos fundamentais da Programação Orientada a Objetos (POO), como:

- Classes e objetos
- Encapsulamento
- Herança
- Polimorfismo
- Abstração (classes abstratas e interfaces)
- Composição
- Tratamento de exceções
- Recursividade
- Interface de linha de comando (CLI)

O sistema permite o cadastro de pessoas e atletas, cálculo do IMC e armazenamento de histórico das consultas realizadas.

---

## Funcionalidades

- Cadastro de pessoas comuns
- Cadastro de atletas
- Cálculo automático do IMC
- Classificação do IMC (OMS)
- Histórico de cálculos realizados
- Exibição do histórico com recursividade
- Menu interativo via terminal

---

## Conceitos de POO Aplicados

### ✔ Abstração
Uso de classes abstratas (`ABC`) e métodos abstratos para definição de comportamento obrigatório.

### ✔ Encapsulamento
Atributos privados com getters e setters com validação.

### ✔ Herança
A classe `Atleta` herda de `Pessoa`, reaproveitando atributos e métodos.

### ✔ Polimorfismo
A classe `Atleta` sobrescreve o método `classificar_imc()`.

### ✔ Composição
A classe `Historico` gerencia o armazenamento dos registros do sistema.

### ✔ Exceções
Classe personalizada `InvalidDataError` para validação de dados.

### ✔ Recursividade
Método `listar_recursivo()` utilizado para exibir o histórico.

---

## Como executar o projeto

### Pré-requisitos:
- Python 3.8 ou superior

### Execução:

```bash
python main.py