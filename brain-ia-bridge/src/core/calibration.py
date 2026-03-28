import math
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class ThresholdConfig:
    baseline_mean: float
    baseline_std: float
    low: float
    high: float


def calibrate_thresholds(
    baseline: List[Dict[str, float]],
    sigma_low: float = 0.5,
    sigma_high: float = 1.5,
) -> ThresholdConfig:
    """
    Calibra limiares adaptativos a partir de um baseline em repouso.
    - low  = mean - sigma_low  * std
    - high = mean + sigma_high * std
    """
    from core.eeg_adapter import compute_score

    if not baseline:
        return ThresholdConfig(
            baseline_mean=0.5,
            baseline_std=0.1,
            low=0.45,
            high=0.65,
        )

    scores = [compute_score(s) for s in baseline]
    mean = sum(scores) / len(scores)
    variance = sum((x - mean) ** 2 for x in scores) / len(scores)
    std = math.sqrt(variance)

    return ThresholdConfig(
        baseline_mean=mean,
        baseline_std=std,
        low=mean - sigma_low * std,
        high=mean + sigma_high * std,
    )


def state_from_score(score: float, low: float, high: float) -> int:
    """
    Converte um score contínuo em estado discreto.
    -1: abaixo do limiar (ruído/desconexão)
     0: zona ambígua/transição
     1: intenção confirmada (acima do limiar alto)
    """
    if score >= high:
        return 1
    if score >= low:
        return 0
    return -1
