"""
Ponto de entrada rápido para testar o pipeline MVP.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from core.eeg_adapter import compute_score
from core.calibration import calibrate_thresholds, state_from_score
from core.hyperbitnet import HyperBitnet
from core.fusion import fusion_vector
from integration.tribe_adapter import to_tribe_command
from integration.neurosity_adapter import NeurosityAdapter, NeurosityConfig


def _mock_sample(focus=0.6, calm=0.5, gamma=0.7):
    import time
    return {"focus": focus, "calm": calm, "gamma": gamma, "timestamp": time.time()}


def main():
    print("=== brain-ia-bridge MVP ===\n")

    # Gera baseline sintético
    baseline = [_mock_sample(0.4, 0.4, 0.4) for _ in range(20)]
    th = calibrate_thresholds(baseline)
    print(f"Calibração: low={th.low:.4f} high={th.high:.4f}\n")

    # Simula amostras de teste
    test_samples = [
        _mock_sample(0.3, 0.3, 0.3),  # abaixo -> state -1
        _mock_sample(0.5, 0.5, 0.5),  # médio  -> state 0
        _mock_sample(0.8, 0.8, 0.8),  # alto   -> state 1
    ]

    for sample in test_samples:
        score = compute_score(sample)
        state = state_from_score(score, th.low, th.high)

        net = HyperBitnet(n_nodes=8)
        net.inject_state(state)
        intent = fusion_vector(net.states, net.quantum_states)
        cmd = to_tribe_command(intent)

        print(
            {
                "score": round(score, 4),
                "state": state,
                "command": cmd["command"],
                "energy": round(sum(intent), 4),
            }
        )

    print("\nMVP OK.")


if __name__ == "__main__":
    main()
