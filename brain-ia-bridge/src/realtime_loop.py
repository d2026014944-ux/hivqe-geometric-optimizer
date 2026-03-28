"""
Loop realtime com stream simulado (sem dependência de hardware).
Útil para testar o pipeline localmente.
"""
import time
from collections import deque, Counter
from typing import Dict

from core.eeg_adapter import compute_score
from core.calibration import calibrate_thresholds, state_from_score, ThresholdConfig
from core.hyperbitnet import HyperBitnet
from core.fusion import fusion_vector
from integration.tribe_adapter import to_tribe_command
from integration.neurosity_adapter import NeurosityAdapter, NeurosityConfig


def _run_baseline(adapter: NeurosityAdapter, seconds: int = 5, hz: int = 10):
    import threading

    buffer = []
    target = seconds * hz
    done = {"flag": False}

    def on_sample(s: Dict[str, float]):
        if len(buffer) < target:
            buffer.append(s)
        else:
            done["flag"] = True

    t = threading.Thread(
        target=lambda: adapter.start_stream(on_sample=on_sample, hz=float(hz)),
        daemon=True,
    )
    t.start()
    while not done["flag"]:
        time.sleep(0.05)
    adapter.stop_stream()
    t.join(timeout=1.0)
    return buffer


def main():
    config = NeurosityConfig(device_id="mock", email="", password="")
    adapter = NeurosityAdapter(config=config, use_mock_stream=True)
    adapter.connect()

    print("Coletando baseline simulado...")
    baseline = _run_baseline(adapter, seconds=5, hz=10)
    th: ThresholdConfig = calibrate_thresholds(baseline)

    print(
        f"Calibração: mean={th.baseline_mean:.4f} std={th.baseline_std:.4f} "
        f"low={th.low:.4f} high={th.high:.4f}"
    )

    window: deque = deque(maxlen=8)
    print("\nLoop simulado (Ctrl+C para parar)...")
    try:
        for _ in range(50):
            sample = adapter._mock_sample()
            score = compute_score(sample)
            state = state_from_score(score, th.low, th.high)
            window.append(state)

            stable = 0
            if len(window) == window.maxlen:
                counts = Counter(window)
                winner, votes = counts.most_common(1)[0]
                stable = winner if votes >= 5 else 0

            net = HyperBitnet(n_nodes=8)
            net.inject_state(stable)
            intent = fusion_vector(net.states, net.quantum_states)
            cmd = to_tribe_command(intent)

            print(
                {
                    "score": round(score, 4),
                    "state": state,
                    "stable": stable,
                    "command": cmd["command"],
                }
            )
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        adapter.disconnect()
        print("Encerrado.")


if __name__ == "__main__":
    main()
