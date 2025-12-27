import logging
import time

n = 50

logging.basicConfig(
    level=logging.INFO,
    filename="fib_log.log",
    filemode="w",
    format="%(asctime)s %(levelname)s %(message)s",
    encoding='utf-8'
)

def fib_iter(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def fib_rec(n):
    if n <= 1:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)

def measure_time(func, n):
    start = time.time()
    result = func(n)
    end = time.time()
    exec_time = end - start
    logging.info(f"Функция {func.__name__} вычислила fib({n}) = {result} за {exec_time:.6f} сек")
    return result, exec_time

def recursive_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += recursive_sum(item)
        else:
            total += item
    return total

print("Фибоначчи")
val_iter, t_iter = measure_time(fib_iter, n)
print(f"Итеративно fib({n}) = {val_iter}, время = {t_iter:.6f} сек")
val_rec, t_rec = measure_time(fib_rec, n)
print(f"Рекурсивно fib({n}) = {val_rec}, время = {t_rec:.6f} сек")

print("Рекурсивная сумма списка")
data = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
s = recursive_sum(data)
print(f"Список: {data}")
print(f"Сумма = {s}")