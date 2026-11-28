import sys
from grafo import Grafo

def bfs_edmonds_karp(grafo:Grafo, s: int, t:int, gf:dict): 
    C = {} #conhecido ou nao
    A = {} #antecessor

    for v in range (1, grafo.qtdVertices() + 1):
        C[v] = False
        A[v] = None

    C[s] = True #vertice fonte começa conhecido

    Q = [] #fila de visitas

    Q.append(s) #enqueue 


    while len(Q) > 0 : # enquanto Q nao estiver vazio
        u = Q.pop(0) #0 pois é fila

        for v in gf[u]: #sendo gf um dicionario, aqui ele vai buscar os vizinhos (se usasse gf[u][v] buscaria o fluxo da aresta)
            if C[v] == False and gf[u][v] > 0: #verifica se o vertice é conhecido e se há fluxo maior que zero entre eles
                C[v] = True
                A[v] = u 

                if v == t: # encontrou o sorvedouro (destino) ent vamos construir o caminho aumentante
                    caminho_aumentante = [t]
                    vertices_do_caminho = t 
                    while vertices_do_caminho != s:
                        vertices_do_caminho = A[vertices_do_caminho]
                        caminho_aumentante.insert(0, vertices_do_caminho) #insere no inicio p <- (w) U p
                    return caminho_aumentante
                Q.append(v)
    return None


def edmonds_karp(grafo: Grafo, s: int, t: int):
    #primeiro, montamos a rede residual
    gf = {}
    for v in range(1, grafo.qtdVertices() + 1):
        gf[v] = {}

    #agora preenchemos a rede com os vertices do grafo original
    for u in range(1, grafo.qtdVertices() + 1):
        vizinhos_de_u = grafo.vizinhos(u)
        
        for v in vizinhos_de_u:
            #aresta normal recebe o peso q tinha no grafo original
            gf[u][v] = grafo.peso(u, v)
            
            #aresta reversa recebe peso 0, se nao existir
            if u not in gf[v]:
                gf[v][u] = 0

    fluxo_maximo = 0

    #enquanto houver caminho aumentante de s até t...
    while True:
        caminho = bfs_edmonds_karp(grafo, s, t, gf) #pegamos algum caminho aumentante aqui
        if caminho is None:
            break

        #vamos achar o gargalo! (menor capacidade do caminho)
        #primeiro, assumimos que o gargalo é a capacidade da primeira aresta
        primeiro_u = caminho[0]
        primeiro_v = caminho[1]
        gargalo = gf[primeiro_u][primeiro_v] #gargalo de u até v

        #comparamos com o resto das arestas no caminho!
        for i in range(len(caminho) - 1):
            u = caminho[i]
            v = caminho[i + 1]
            fluxo = gf[u][v]

            if fluxo < gargalo:
                gargalo = fluxo

        #atualizamos a rede residual com o gargalo encontrado
        for i in range(len(caminho) - 1):
            u = caminho[i]
            v = caminho[i + 1]

            gf[u][v] = gf[u][v] - gargalo  # gasta capacidade na ida
            gf[v][u] = gf[v][u] + gargalo  # libera capacidade na volta

        # soma tudo oq foi enviado
        fluxo_maximo = fluxo_maximo + gargalo

    return fluxo_maximo


if __name__=="__main__":
    if len(sys.argv) == 4:
        args = sys.argv
        arquivo_grafo = args[1]
        grafo = Grafo(arquivo_grafo)
        vertice_s = int(args[2])
        vertice_t = int(args[3])

        fluxo = edmonds_karp(grafo, vertice_s, vertice_t)
        print(fluxo)
    else:
        print("Forneça os argumentos no seguinte formato: \n" \
        "python3 A3_1.py nome_grafo, vertice_origem, vertice_destino")