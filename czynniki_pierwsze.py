def rozklad(n):
    czynniki = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            czynniki.append(d)
            n //= d
        d += 1
    if n > 1:
        czynniki.append(n)
    return czynniki

liczba = int(input("Podaj liczbę: "))
print(f"{liczba} = " + " * ".join(map(str, rozklad(liczba))))
