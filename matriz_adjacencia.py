# Trabalho de Representação Computacional
# Alunos: Lucas Henrique Pereira Rocha e Rian Moraes Carvalho
# Implementação: Grafo usando Matriz de Adjacência

class GrafoMatrizAdjacencia:
    def __init__(self):
        self.vertices = []
        self.matriz = []

    def adicionar_vertice(self, vertice):
        if vertice not in self.vertices:
            self.vertices.append(vertice)
            for linha in self.matriz:
                linha.append(0)
            self.matriz.append([0] * len(self.vertices))
            print(f"Vértice {vertice} adicionado.")
        else:
            print(f"Vértice {vertice} já existe.")

    def remover_vertice(self, vertice):
        if vertice in self.vertices:
            idx = self.vertices.index(vertice)
            self.vertices.pop(idx)
            self.matriz.pop(idx)
            for linha in self.matriz:
                linha.pop(idx)
            print(f"Vértice {vertice} removido.")
        else:
            print("Vértice não encontrado.")

    def adicionar_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            i, j = self.vertices.index(v1), self.vertices.index(v2)
            self.matriz[i][j] = 1
            self.matriz[j][i] = 1
            print(f"Aresta adicionada entre {v1} e {v2}.")
        else:
            print("Um dos vértices não existe.")

    def remover_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            i, j = self.vertices.index(v1), self.vertices.index(v2)
            self.matriz[i][j] = 0
            self.matriz[j][i] = 0
            print(f"Aresta entre {v1} e {v2} removida.")
        else:
            print("Vértices inválidos.")

    def grau_vertices(self):
        for i, v in enumerate(self.vertices):
            grau = sum(self.matriz[i])
            print(f"Grau de {v}: {grau}")

    def existe_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            i, j = self.vertices.index(v1), self.vertices.index(v2)
            return self.matriz[i][j] == 1
        return False

    def vizinhos(self, v):
        if v in self.vertices:
            i = self.vertices.index(v)
            viz = [self.vertices[j] for j in range(len(self.vertices)) if self.matriz[i][j] == 1]
            print(f"Vizinhos de {v}: {viz}")
        else:
            print("Vértice não encontrado.")

    def percurso_possivel(self, percurso):
        for i in range(len(percurso)-1):
            if not self.existe_aresta(percurso[i], percurso[i+1]):
                return False
        return True


if __name__ == "__main__":
    g = GrafoMatrizAdjacencia()
    g.adicionar_vertice("A")
    g.adicionar_vertice("B")
    g.adicionar_vertice("C")
    g.adicionar_aresta("A", "B")
    g.adicionar_aresta("B", "C")
    g.grau_vertices()
    g.vizinhos("A")
    print("Percurso A -> B -> C é possível?", g.percurso_possivel(["A", "B", "C"]))
