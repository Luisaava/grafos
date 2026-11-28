import sys
from grafo import Grafo
import random
import heapq
from itertools import chain, combinations

inf = float('inf')

def power_set(c):
    s = list(c)
    return [list(sub) for sub in chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))]

def bincod_subset(subset, set_size):
    cod = 0
    for el in subset:
        cod += 2**(set_size - el)
    return cod

def index_order(p_set, set_size):
    s_ord = [None] * len(p_set)
    for subset in p_set:
        s_ord[bincod_subset(subset, set_size)] = subset
    return s_ord

def cim(grafo: Grafo):
    # conjunto potencia
    p_set = power_set(grafo.getVertices())
    p_set.reverse() # ordenado pelas cardinalidades em ordem decrescente
    r = list()
    edges = grafo.getArestas()
    max_indep_set_size = 1
    for x in p_set:
        if len(x) < max_indep_set_size:
            break
        c = True
        for v in x:
            for u in x:
                if (u, v) in edges or (v, u) in edges:
                    c = False
                    break
            if not c:
                break
        if c:
            max_indep_set_size = len(x)
            # uniao de r e x
            r.append(x)
    return r


def lawler(grafo: Grafo):
    num_vertices = grafo.qtdVertices()
    x = [None] * (2**num_vertices)
    escolha = [None] * (2**num_vertices)  # guarda o CIM escolhido para cada estado s
    x[0] = 0
    p_set = power_set(grafo.getVertices())
    p_set_ord = index_order(p_set, num_vertices)
    p_set_ord.remove([])
    for r in p_set_ord:
        s = bincod_subset(r, num_vertices)
        x[s] = inf
        temp_edges = list()
        for e in grafo.getArestas():
            u = e[0]
            v = e[1]
            if u in r and v in r:
                temp_edges.append(e)
        g_prime = Grafo(None, V=r, E=temp_edges)
        for ind_subset in cim(g_prime):
            i = bincod_subset([v for v in r if v not in ind_subset] , num_vertices)
            if x[i] + 1 < x[s]:
                x[s] = x[i] + 1
                escolha[s] = ind_subset  # salva o grupo de vértices que recebe a mesma cor

    # Reconstrução da coloração válida a partir do grafo completo
    cores = {}
    cor_atual = 1
    s_atual = (2**num_vertices) - 1

    while s_atual > 0:
        grupo = escolha[s_atual]
        for v in grupo:
            cores[v] = cor_atual
        s_atual -= bincod_subset(grupo, num_vertices)
        cor_atual += 1

    return x[(2**num_vertices) - 1], cores


if __name__=="__main__":
    if len(sys.argv) == 2:
        args = sys.argv
        arquivo_grafo = args[1]
        grafo = Grafo(arquivo_grafo)
        col_minima = lawler(grafo)
        print(col_minima[0])
        cores = dict(sorted(col_minima[1].items()))
        
        print(str([v for v in cores.values()])[1:-1])
        

    else:
        print("Forneça os argumentos no seguinte formato: \n" \
        "python3 A3_3.py nome_grafo")
        # grafo = Grafo('/home/lucasszalves/disciplinas_UFSC/disciplinas_26.2/grafos/trabalhos/arquivos_grafos/instancias/coloracao/corWiki.net')
        # col_minima = lawler(grafo)
        # print(col_minima[0])
