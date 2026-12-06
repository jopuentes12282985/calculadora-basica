from main import *

assert calcular(4, 2, '/') == 2
assert calcular(3, 5, '+') == 8
try: calcular(1, 0, '/')
except ZeroDivisionError: pass
else: raise AssertionError('División por cero')

print("PASS: calculadora-basica")
