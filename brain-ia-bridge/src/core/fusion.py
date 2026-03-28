from typing import List


def fusion_vector(states: List[int], quantum_states: List[float]) -> List[float]:
    """
    Funde estados clássicos e quânticos em um vetor de intenção contínuo.
    Cada elemento do vetor é a média ponderada: estado * amplitude quântica.
    """
    if len(states) != len(quantum_states):
        raise ValueError("states e quantum_states devem ter o mesmo comprimento.")

    return [s * q for s, q in zip(states, quantum_states)]
