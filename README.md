# Calculadora Basica
Uma calculadora simples feita em Python que realiza as quatro operações básicas: adição, subtração, multiplicação e divisão.
## Pré-requisitos
É necessário ter o **Python 3** instalado.
Para verificar, execute no terminal:
```python
python3 --version
```
## Como executar
No terminal, entre na pasta do projeto e execute:
```python
python3 calculadora.py
```
## Como funciona
O programa começa pedindo dois números e a operação que será realizada.
- `input()` recebe os números e a operação escolhida.
- `float()` permite trabalhar com números decimais.
- `strip()` remove espaços extras da operação digitada.
- `if` e `elif` verificam qual operação foi escolhida.
- Para a divisão, existe uma verificação para evitar divisão por zero.
- Caso seja digitada uma operação diferente de `+`, `-`, `*` ou `/`, o programa informa que a operação é inválida.
 
## Exemplo de execução

```text
========================================
           CALCULADORA BÁSICA
========================================

Digite o primeiro número: 10

Escolha a operação:
 + : Adição
 - : Subtração
 * : Multiplicação
 / : Divisão
Digite a operação (+, -, *, /): *

Digite o segundo número: 5

Resultado: 10.0 * 5.0 = 50.0
```

## Sobre os Autores

- Alice Fernandes Barbosa - @alicefbarbosa - 326128348

- Ana Carolina de Sousa Freitas - @AnaFreitas1 - 325132932

**Atividade 2 da disciplina de Gestão e Qualidade de Software.**





