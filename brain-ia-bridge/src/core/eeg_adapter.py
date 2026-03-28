from typing import Dict


def compute_score(sample: Dict[str, float]) -> float:
    """
    Calcula um score escalar 0..1 a partir das features do sample.
    Combina focus, calm e gamma com pesos iguais.
    """
    focus = sample.get("focus", 0.0)
    calm = sample.get("calm", 0.0)
    gamma = sample.get("gamma", 0.0)
    return (focus + calm + gamma) / 3.0
