# Trabalho de Representação Computacional
# Alunos: Lucas Henrique Pereira Rocha e Rian Moraes Carvalho
# Implementação: Grafo usando Lista de Arestas

class GrafoListaArestas:
    def __init__(self):
        self.vertices = []
        self.arestas = []

    def adicionar_vertice(self, vertice):
        if vertice not in self.vertices:
            self.vertices.append(vertice)
            print(f"Vértice {vertice} adicionado.")
        else:
            print(f"Vértice {vertice} já existe.")

    def remover_vertice(self, vertice):
        if vertice in self.vertices:
            self.vertices.remove(vertice)
            self.arestas = [a for a in self.arestas if vertice not in a]
            print(f"Vértice {vertice} removido.")
        else:
            print("Vértice não encontrado.")

    def adicionar_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            if (v1, v2) not in self.arestas and (v2, v1) not in self.arestas:
                self.arestas.append((v1, v2))
                print(f"Aresta adicionada entre {v1} e {v2}.")
            else:
                print("Aresta já existe.")
        else:
            print("Um dos vértices não existe.")

    def remover_aresta(self, v1, v2):
        if (v1, v2) in self.arestas:
            self.arestas.remove((v1, v2))
        elif (v2, v1) in self.arestas:
            self.arestas.remove((v2, v1))
        else:
            print("Aresta não encontrada.")

    def grau_vertices(self):
        for v in self.vertices:
            grau = sum(1 for a in self.arestas if v in a)
            print(f"Grau de {v}: {grau}")

    def existe_aresta(self, v1, v2):
        return (v1, v2) in self.arestas or (v2, v1) in self.arestas

    def vizinhos(self, v):
        viz = []
        for a in self.arestas:
            if a[0] == v:
                viz.append(a[1])
            elif a[1] == v:
                viz.append(a[0])
        print(f"Vizinhos de {v}: {viz}")

    def percurso_possivel(self, percurso):
        for i in range(len(percurso)-1):
            if not self.existe_aresta(percurso[i], percurso[i+1]):
                return False
        return True


if __name__ == "__main__":
    g = GrafoListaArestas()
    g.adicionar_vertice("A")
    g.adicionar_vertice("B")
    g.adicionar_vertice("C")
    g.adicionar_aresta("A", "B")
    g.adicionar_aresta("B", "C")
    g.grau_vertices()
    g.vizinhos("A")
    print("Percurso A -> B -> C é possível?", g.percurso_possivel(["A", "B", "C"]))
