"""
HyperBitnet — Simulação de rede quântica-inspirada baseada em grafos.

Implementa:
- bitnet_efficient_matrix: matriz de pesos com base BitNet (~1.58)
- HyperBitnet: grafo com estados binários e quânticos por nó
- hyperbitnet_matrix_fusion: fusão de estado da rede com a matriz de pesos
"""

import random

import networkx as nx
import numpy as np
from scipy.special import softmax

# Base do BitNet (~2^(2/3) ≈ 1.58) usada para quantização de pesos.
BITNET_BASE = 1.58


def bitnet_efficient_matrix(size: int, base: float = BITNET_BASE) -> np.ndarray:
    """Cria uma matriz size×size onde o elemento [i, j] = base^(i*size + j).

    A base 1.58 (≈ 2^(2/3)) é a mesma utilizada na quantização BitNet 1.58-bit,
    que mapeia pesos para {-1, 0, +1} de forma eficiente.

    Args:
        size: Dimensão da matriz quadrada.
        base: Base da exponencial (padrão: BITNET_BASE = 1.58).

    Returns:
        Matriz numpy de shape (size, size) com valores float64.
    """
    return np.fromfunction(
        lambda i, j: base ** (i * size + j),
        (size, size),
        dtype=np.float64,
    )


class HyperBitnet:
    """Rede quântica-inspirada sobre grafo NetworkX.

    Cada nó possui:
    - ``states``: estado binário clássico {0, 1}.
    - ``quantum_states``: amplitude quântica contínua em [0, 1].

    As arestas armazenam um peso (``weight``) que representa a força de
    acoplamento quântico entre os dois nós vizinhos.
    """

    def __init__(self, num_nodes: int) -> None:
        """Inicializa a rede com ``num_nodes`` nós sem arestas.

        Args:
            num_nodes: Número de nós do grafo.
        """
        self.graph = nx.Graph()
        self.graph.add_nodes_from(range(num_nodes))
        self.states = {node: random.choice([0, 1]) for node in self.graph.nodes()}
        self.quantum_states = {
            node: np.random.random() for node in self.graph.nodes()
        }

    def connect_quantum_nodes(self, num_edges: int) -> None:
        """Adiciona ``num_edges`` arestas aleatórias com pesos quânticos.

        Args:
            num_edges: Número de arestas a adicionar. Pares de nós são
                       amostrados sem reposição; se o grafo for pequeno
                       pode haver arestas duplicadas entre os mesmos nós
                       (o que no NetworkX simples sobrescreve o peso).
        """
        nodes = list(self.graph.nodes())
        for _ in range(num_edges):
            node1, node2 = random.sample(nodes, 2)
            quantum_strength = np.random.random()
            self.graph.add_edge(node1, node2, weight=quantum_strength)

    def update_node_state(self, node: int) -> None:
        """Atualiza o estado binário e quântico de um nó.

        O estado clássico é atualizado comparando a soma ponderada dos
        vizinhos com o limiar ``len(neighbors) / BITNET_BASE``.

        O estado quântico é atualizado via softmax das amplitudes dos vizinhos,
        capturando o efeito de interferência/normalização quântica.

        Args:
            node: Identificador do nó a atualizar.
        """
        neighbors = list(self.graph.neighbors(node))
        if not neighbors:
            return

        neighbor_states = [
            self.states[n] * self.graph[node][n]["weight"] for n in neighbors
        ]
        self.states[node] = int(sum(neighbor_states) > len(neighbors) / BITNET_BASE)
        self.quantum_states[node] = softmax(
            [self.quantum_states[n] for n in neighbors]
        )[0]

    def run_quantum_simulation(self, num_steps: int) -> None:
        """Executa a simulação por ``num_steps`` passos de tempo.

        Em cada passo, todos os nós são atualizados sequencialmente.

        Args:
            num_steps: Número de iterações da simulação.
        """
        for _ in range(num_steps):
            for node in self.graph.nodes():
                self.update_node_state(node)


def hyperbitnet_matrix_fusion(
    hyperbitnet: HyperBitnet, bit_matrix: np.ndarray
) -> np.ndarray:
    """Funde os estados da rede HyperBitnet com a matriz de pesos BitNet.

    Para cada par de nós (i, j) conectados por uma aresta, o elemento da
    matriz de fusão é::

        fusion[i, j] = bit_matrix[i, j]
                       * states[i] * states[j]
                       * quantum_states[i] * quantum_states[j]

    Pares sem aresta produzem zero, tornando a matriz esparsa de acordo com
    a topologia do grafo.

    Args:
        hyperbitnet: Instância de HyperBitnet já simulada.
        bit_matrix: Matriz quadrada de pesos (shape deve coincidir com o
                    número de nós da rede).

    Returns:
        Matriz de fusão numpy de shape (node_count, node_count).

    Raises:
        ValueError: Se o número de nós não coincidir com o tamanho da matriz.
    """
    node_count = len(hyperbitnet.graph.nodes())
    matrix_size = bit_matrix.shape[0]

    if node_count != matrix_size:
        raise ValueError(
            f"O número de nós do HyperBitnet ({node_count}) deve coincidir "
            f"com o tamanho da matriz ({matrix_size})."
        )

    fusion_result = np.zeros((node_count, node_count), dtype=np.float64)

    for i in range(node_count):
        for j in range(node_count):
            if hyperbitnet.graph.has_edge(i, j):
                fusion_result[i, j] = (
                    bit_matrix[i, j]
                    * hyperbitnet.states[i]
                    * hyperbitnet.states[j]
                    * hyperbitnet.quantum_states[i]
                    * hyperbitnet.quantum_states[j]
                )

    return fusion_result


if __name__ == "__main__":
    SIZE = 10
    bit_matrix = bitnet_efficient_matrix(SIZE)
    hyperbitnet = HyperBitnet(SIZE)
    hyperbitnet.connect_quantum_nodes(20)

    print("Estados Quânticos Iniciais:")
    print(hyperbitnet.quantum_states)

    hyperbitnet.run_quantum_simulation(10)

    print("\nEstados Quânticos Finais:")
    print(hyperbitnet.quantum_states)

    fusion_matrix = hyperbitnet_matrix_fusion(hyperbitnet, bit_matrix)
    print("\nMatriz de Fusão HyperBitnet:")
    print(fusion_matrix)
