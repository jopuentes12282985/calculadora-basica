"""Arithmetic with input validation."""

import operator

def calcular(a, b, op):
    operaciones = {'+':operator.add, '-':operator.sub, '*':operator.mul, '/':operator.truediv}
    if op not in operaciones: raise ValueError('Operación desconocida')
    return operaciones[op](a, b)
