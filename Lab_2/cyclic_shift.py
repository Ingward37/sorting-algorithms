
def prefix_function(s):
    pi = [0] * len(s)

    for i in range(1, len(s)):
        j = pi[i - 1]

        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]

        if s[i] == s[j]:
            j += 1

        pi[i] = j

    return pi


def find_all(text, pattern):
    pi = prefix_function(pattern)
    result = []
    j = 0

    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j - 1]

        if text[i] == pattern[j]:
            j += 1

        if j == len(pattern):
            result.append(i - len(pattern) + 1)
            j = pi[j - 1]

    return result


S = input().strip()
T = input().strip()

if len(S) != len(T):
    print(-1)
else:
    n = len(S)

    # Удваиваем строку S
    doubled = S + S

    # Ищем все вхождения T
    positions = find_all(doubled[:2 * n - 1], T)

    # Оставляем только позиции первого оборота
    shifts = [(n - pos) % n for pos in positions if pos < n]

    if shifts:
        print(min(shifts))
    else:
        print(-1)
