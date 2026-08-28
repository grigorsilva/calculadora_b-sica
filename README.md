#  Calculadora Interativa em Python (com Laço `while`)

Uma calculadora em linha de comando desenvolvida em Python com suporte a repetição contínua, validação robusta de entradas e prevenção de falhas em tempo de execução.

---

##  Funcionalidades

- **Operações Básicas:** Adição (`+`), Subtração (`-`), Multiplicação (`*`) e Divisão (`/`).
- **Execução Contínua:** Estrutura baseada em loop infinito (`while True`) que permite múltiplos cálculos sem reiniciar o script.
- **Tratamento de Erros e Exceções:** 
  - Captura de entradas não numéricas com `try / except (ValueError)`.
  - Tratamento preventivo contra **divisão por zero**.
  - Validação de operadores válidos e restrição a um único caractere.
- **Encerramento Flexível:** Opção de saída avaliada dinamicamente com métodos de string (`.lower()` e `.startswith('s')`).

---

##  Conceitos e Ferramentas Praticadas

* **Controle de Fluxo:** `while True`, instruções `continue` e `break`.
* **Tratamento de Exceções:** Bloco `try / except ValueError` para conversão segura de tipos (`float`).
* **Estruturas Condicionais:** Encadeamento lógico com `if / elif / else`.
* **Manipulação de Strings:** `.lower()`, `.startswith()`, `len()` e o operador de pertinência `in`.
* **Formatação de Saída:** Interpolação moderna com *f-strings*.

---

##  Exemplo de Uso

```text
Digite um número: 15.5
Digite outro número: 2
Digite o operador (+-/*): *

Realizando sua conta. Confira o resultado abaixo:
15.5 * 2.0 = 31.0

Quer sair? [s]im: n

Digite um número: 10
Digite outro número: 0
Digite o operador (+-/*): /

Realizando sua conta. Confira o resultado abaixo:
Erro: Não é possível dividir por zero.

Quer sair? [s]im: sim
Calculadora encerrada. Até mais!