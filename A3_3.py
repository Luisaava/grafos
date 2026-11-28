import sys
from grafo import Grafo
import random
import heapq
from itertools import chain, combinations

inf = float('inf')

def power_set(c):
    s = list(c)
    return chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))

if __name__=="__main__":
    if len(sys.argv) == 2:
        args = sys.argv
        arquivo_grafo = args[1]
        grafo = Grafo(arquivo_grafo)


    else:
        print("Forneça os argumentos no seguinte formato: \n" \
        "python3 A2_3.py nome_grafo")