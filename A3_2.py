import sys
from grafo import Grafo


def BFS(grafo: Grafo, mate: dict, D: dict): #D é vetor de distancias, mate nossos emparelhamentos
    Q = [] #fila improvisada
    X = range(1, (grafo.qtdVertices() // 2) + 1) #temos dois grupos, X é o primeiro

    for vertice_x in X: #cada vertice do lado X
        if mate[vertice_x] is None: #bota na lista apenas os vertices livres de X
            D[vertice_x] = 0
            Q.append(vertice_x)
        else:
            D[vertice_x] = float("inf") #vertice n descoberto

    D[None] = float("inf") #qualquer vertice livre em Y começa com infinito

    while len(Q) > 0:  # enquanto houver vértices de X na fila para explorar...
        vertice_x = Q.pop(0)  # tira o vértice da fila para analisar os vizinhos dele
        if D[vertice_x] < D[None]:  # "freio" para não explorar caminhos mais longos que o mínimo já achado
            for y in grafo.vizinhos(vertice_x):
                # verifica se o par atual de y (ou None, se y estiver livre) ainda não foi visitado
                if D[mate[y]] == float("inf"):
                    # atualiza a distância do par de y (próximo vértice de X, ou None) para a camada seguinte
                    D[mate[y]] = D[vertice_x] + 1
                    Q.append(mate[y])  # coloca esse próximo vértice de X (ou None) na fila Q

    return D[None] != float("inf")


def DFS(grafo: Grafo, mate: dict, x: int, D: dict): #forma os emparelhamentos
    if x is not None:
        for y in grafo.vizinhos(x): #testa cada y pro x
            if D[mate[y]] == D[x] + 1: #verifica se a camada do par de y é igual a camada de x + 1
                if DFS(grafo, mate, mate[y], D):
                    mate[y] = x #forma a dupla aqui! 
                    mate[x] = y
                    return True
        D[x] = float("inf") # se nenhum vizinho fechou caminho, marca x como beco sem saída por enquanto
        return False

    return True #chegou em None (vértice y livre encontrado)


def hopcroft_karp(grafo: Grafo): #recebe grafo bipartido nao dirigido e nao ponderado
    X = range(1, (grafo.qtdVertices() // 2) + 1)

    D = {} #camadas
    mate = {} #pares
    for v in range(1, grafo.qtdVertices() + 1): #percorre tudo e inicializa D e mate
        D[v] = float("inf") #ninguem com distancia calculada
        mate[v] = None #td mundo livre
    D[None] = float("inf") #inicializa distancia

    #contador de pares
    qtd_pares = 0

    while BFS(grafo, mate, D):#mapeia caminhos mais curtos ate algum y
        for x in X:
            if mate[x] is None:
                if DFS(grafo, mate, x, D): #tenta formar par ou alterar algum
                    qtd_pares = qtd_pares + 1

    return qtd_pares, mate


if __name__ == "__main__":
    if len(sys.argv) == 2:
        arquivo_grafo = sys.argv[1]
        grafo = Grafo(arquivo_grafo)

        qtd_pares, mate = hopcroft_karp(grafo)

        #quantidade de emparelhamentos
        print(qtd_pares)

        X = range(1, (grafo.qtdVertices() // 2) + 1)
        arestas = []
        for x in X:
            if mate[x] is not None:
                arestas.append(f"{x}-{mate[x]}")

        print(", ".join(arestas))
    else:
        print("Forneça os argumentos no seguinte formato:\n"
              "python3 A3_2.py caminho_do_arquivo")