# Trabalho de Representação Computacional
# Alunos: Lucas Henrique Pereira Rocha e Rian Moraes Carvalho
# Implementação: Grafo usando Lista de Adjacência

class GrafoListaAdjacencia:
    def __init__(self):
        self.grafo = {}

    def adicionar_vertice(self, vertice):
        if vertice not in self.grafo:
            self.grafo[vertice] = []
            print(f"Vértice {vertice} adicionado.")
        else:
            print(f"Vértice {vertice} já existe.")

    def remover_vertice(self, vertice):
        if vertice in self.grafo:
            self.grafo.pop(vertice)
            for v in self.grafo:
                if vertice in self.grafo[v]:
                    self.grafo[v].remove(vertice)
            print(f"Vértice {vertice} removido.")
        else:
            print("Vértice não encontrado.")

    def adicionar_aresta(self, v1, v2):
        if v1 in self.grafo and v2 in self.grafo:
            self.grafo[v1].append(v2)
            self.grafo[v2].append(v1)
            print(f"Aresta adicionada entre {v1} e {v2}.")
        else:
            print("Um dos vértices não existe.")

    def remover_aresta(self, v1, v2):
        if v1 in self.grafo and v2 in self.grafo:
            if v2 in self.grafo[v1]:
                self.grafo[v1].remove(v2)
                self.grafo[v2].remove(v1)
                print(f"Aresta entre {v1} e {v2} removida.")
            else:
                print("Aresta não encontrada.")
        else:
            print("Vértices inválidos.")

    def grau_vertices(self):
        for v in self.grafo:
            print(f"Grau de {v}: {len(self.grafo[v])}")

    def existe_aresta(self, v1, v2):
        return v2 in self.grafo.get(v1, [])

    def vizinhos(self, v):
        if v in self.grafo:
            print(f"Vizinhos de {v}: {self.grafo[v]}")
        else:
            print("Vértice não encontrado.")

    def percurso_possivel(self, percurso):
        for i in range(len(percurso)-1):
            if percurso[i+1] not in self.grafo.get(percurso[i], []):
                return False
        return True


if __name__ == "__main__":
    g = GrafoListaAdjacencia()
    g.adicionar_vertice("A")
    g.adicionar_vertice("B")
    g.adicionar_aresta("A", "B")
    g.grau_vertices()
    print("Percurso A -> B é possível?", g.percurso_possivel(["A", "B"]))
