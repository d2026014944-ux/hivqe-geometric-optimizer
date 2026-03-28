from typing import Dict, List


def to_tribe_command(intent: List[float]) -> Dict[str, str]:
    """
    Traduz um vetor de intenção (saída da fusão HyperBitnet) em um comando
    de alto nível para o sistema TRIBE.

    Lógica simples baseada na energia total do vetor:
    - energia >= 0.7 * n: CONFIRM (intenção forte)
    - energia >= 0.3 * n: STANDBY (intenção parcial)
    - energia <  0.3 * n: IDLE    (sem intenção detectada)
    """
    if not intent:
        return {"command": "IDLE"}

    energy = sum(intent)
    n = len(intent)

    if energy >= 0.7 * n:
        command = "CONFIRM"
    elif energy >= 0.3 * n:
        command = "STANDBY"
    else:
        command = "IDLE"

    return {"command": command, "energy": f"{energy:.4f}"}
