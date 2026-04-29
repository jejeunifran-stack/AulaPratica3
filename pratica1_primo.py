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