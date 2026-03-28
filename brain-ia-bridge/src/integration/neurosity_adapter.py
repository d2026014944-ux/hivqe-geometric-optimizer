from dataclasses import dataclass
from typing import Callable, Dict, Optional
import time
import random


@dataclass
class NeurosityConfig:
    device_id: str
    email: str
    password: str


class NeurosityAdapter:
    """
    Adapter (stub) para integração com Neurosity SDK.
    Objetivo:
    - padronizar saída em um dicionário de features 0..1
    - permitir troca fácil entre stream simulado e stream real
    """

    def __init__(self, config: NeurosityConfig, use_mock_stream: bool = True):
        self.config = config
        self.use_mock_stream = use_mock_stream
        self._connected = False
        self._streaming = False

        # placeholders para o SDK real
        self._sdk = None
        self._subscription = None

    def connect(self) -> None:
        """
        No modo real:
        - inicializa SDK
        - autentica
        - seleciona device_id
        """
        if self.use_mock_stream:
            self._connected = True
            return

        # TODO: integrar SDK real aqui
        # Exemplo conceitual:
        # self._sdk = NeurositySDK(...)
        # self._sdk.login({"email": self.config.email, "password": self.config.password})
        # self._sdk.select_device(self.config.device_id)
        self._connected = True

    def disconnect(self) -> None:
        self.stop_stream()
        self._connected = False

    def _normalize_feature(self, value: float, min_v: float = 0.0, max_v: float = 1.0) -> float:
        if max_v <= min_v:
            return 0.0
        x = (value - min_v) / (max_v - min_v)
        return max(0.0, min(1.0, x))

    def _mock_sample(self) -> Dict[str, float]:
        """
        Simula features já 'semânticas', estilo focus/calm + banda gamma normalizada.
        """
        focus = random.uniform(0.2, 0.9)
        calm = random.uniform(0.2, 0.8)
        gamma = random.uniform(0.2, 0.9)

        return {
            "focus": self._normalize_feature(focus),
            "calm": self._normalize_feature(calm),
            "gamma": self._normalize_feature(gamma),
            "timestamp": time.time(),
        }

    def start_stream(self, on_sample: Callable[[Dict[str, float]], None], hz: float = 10.0) -> None:
        """
        Inicia stream contínuo.
        on_sample: callback que recebe dict de features (0..1)
        """
        if not self._connected:
            raise RuntimeError("NeurosityAdapter not connected. Call connect() first.")

        self._streaming = True

        if self.use_mock_stream:
            interval = 1.0 / max(1.0, hz)
            while self._streaming:
                sample = self._mock_sample()
                on_sample(sample)
                time.sleep(interval)
            return

        # TODO: stream real do SDK
        # Exemplo conceitual:
        # self._subscription = self._sdk.calm().subscribe(lambda data: ...)
        # self._sdk.focus().subscribe(lambda data: ...)
        # self._sdk.brainwaves("powerByBand").subscribe(lambda data: ...)
        #
        # combinar sinais assíncronos em um dict único:
        # {"focus": ..., "calm": ..., "gamma": ..., "timestamp": ...}
        pass

    def stop_stream(self) -> None:
        self._streaming = False
        if self._subscription is not None:
            # TODO: unsubscribe real
            self._subscription = None


def merge_neurosity_signals(
    focus_value: Optional[float],
    calm_value: Optional[float],
    gamma_value: Optional[float],
) -> Dict[str, float]:
    """
    Helper para unificar sinais vindos de observables diferentes.
    Entrada esperada em 0..1 (ou None).
    """
    def safe(v: Optional[float]) -> float:
        if v is None:
            return 0.0
        return max(0.0, min(1.0, float(v)))

    return {
        "focus": safe(focus_value),
        "calm": safe(calm_value),
        "gamma": safe(gamma_value),
        "timestamp": time.time(),
    }
