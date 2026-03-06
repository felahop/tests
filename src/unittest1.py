def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    # Ваш алгоритм
    d = b ** 2 - 4 * a * c
    return d

def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    d = discriminant(a, b, c)

    if d < 0:
        return "корней нет"
    elif d > 0:
        res1 = (-b + d ** 0.5) / 2 * a
        res2 = (-b - d ** 0.5) / 2 * a
        return res1, res2
    elif d == 0:
        return -b / (2 * a)

