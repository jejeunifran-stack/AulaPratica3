# Explicação do Código de Verificação de Números Primos

Este documento explica linha a linha as duas funções implementadas em `pratica1_primo.py` para verificar se um número é primo.

## Função Básica: `is_prime_basic(n)`

```python
def is_prime_basic(n):
    """
    Verifica se um número é primo de forma básica.
    Um número primo é maior que 1 e não tem divisores positivos além de 1 e ele mesmo.
    """
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
```

### Explicação Linha a Linha:

1. `def is_prime_basic(n):` - Define a função chamada `is_prime_basic` que recebe um parâmetro `n` (o número a ser verificado).

2. `"""` - Início da docstring (documentação da função).

3. `Verifica se um número é primo de forma básica.` - Descrição da função.

4. `Um número primo é maior que 1 e não tem divisores positivos além de 1 e ele mesmo.` - Explicação do conceito de número primo.

5. `"""` - Fim da docstring.

6. `if n <= 1:` - Verifica se `n` é menor ou igual a 1. Números ≤ 1 não são primos.

7. `return False` - Retorna `False` se a condição acima for verdadeira.

8. `for i in range(2, n):` - Inicia um loop que itera de 2 até `n-1`. Verifica possíveis divisores.

9. `if n % i == 0:` - Verifica se `n` é divisível por `i` (resto da divisão é 0).

10. `return False` - Se divisível, retorna `False` (não é primo).

11. `return True` - Se nenhum divisor foi encontrado, retorna `True` (é primo).

## Função Otimizada: `is_prime_optimized(n)`

```python
def is_prime_optimized(n):
    """
    Verifica se um número é primo de forma otimizada.
    Otimizações: verifica apenas até a raiz quadrada de n, trata números pares separadamente.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
```

### Explicação Linha a Linha:

1. `def is_prime_optimized(n):` - Define a função chamada `is_prime_optimized` que recebe um parâmetro `n`.

2. `"""` - Início da docstring.

3. `Verifica se um número é primo de forma otimizada.` - Descrição da função.

4. `Otimizações: verifica apenas até a raiz quadrada de n, trata números pares separadamente.` - Explica as otimizações aplicadas.

5. `"""` - Fim da docstring.

6. `if n <= 1:` - Mesmo que na função básica: números ≤ 1 não são primos.

7. `return False` - Retorna `False`.

8. `if n <= 3:` - Verifica se `n` é 2 ou 3, que são primos.

9. `return True` - Retorna `True` para 2 e 3.

10. `if n % 2 == 0 or n % 3 == 0:` - Verifica se `n` é par ou divisível por 3. Se sim, não é primo.

11. `return False` - Retorna `False`.

12. `i = 5` - Inicializa `i` com 5 (próximo candidato após 2 e 3).

13. `while i * i <= n:` - Loop enquanto `i` ao quadrado for menor ou igual a `n` (até a raiz quadrada).

14. `if n % i == 0 or n % (i + 2) == 0:` - Verifica se `n` é divisível por `i` ou `i+2` (pula múltiplos de 2 e 3).

15. `return False` - Se divisível, retorna `False`.

16. `i += 6` - Incrementa `i` por 6 para o próximo candidato (5, 11, 17, etc.).

17. `return True` - Se nenhum divisor foi encontrado, retorna `True`.