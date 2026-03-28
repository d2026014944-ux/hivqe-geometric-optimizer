import random
from typing import List


class HyperBitnet:
    """
    Rede de nós binários com estado quântico associado.
    Cada nó tem um estado clássico (0/1) e um estado quântico (amplitude 0..1).
    """

    def __init__(self, n_nodes: int = 8):
        self.n_nodes = n_nodes
        self.states: List[int] = [0] * n_nodes
        self.quantum_states: List[float] = [0.5] * n_nodes

    def inject_state(self, state: int) -> None:
        """
        Propaga um estado externo (-1, 0, 1) pela rede.
        - state=1:  polariza nós para 1 com amplitudes altas
        - state=-1: polariza nós para 0 com amplitudes baixas
        - state=0:  distribui aleatoriamente (zona de transição)
        """
        for i in range(self.n_nodes):
            if state == 1:
                self.states[i] = 1
                self.quantum_states[i] = random.uniform(0.6, 1.0)
            elif state == -1:
                self.states[i] = 0
                self.quantum_states[i] = random.uniform(0.0, 0.4)
            else:
                self.states[i] = random.randint(0, 1)
                self.quantum_states[i] = random.uniform(0.3, 0.7)

    def reset(self) -> None:
        self.states = [0] * self.n_nodes
        self.quantum_states = [0.5] * self.n_nodes
