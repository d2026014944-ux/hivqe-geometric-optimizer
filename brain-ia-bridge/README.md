# brain-ia-bridge

Bridge de integração entre EEG (Crown/Neurosity), HyperBitnet e TRIBE para experimentos de biofeedback e decodificação de intenção em tempo real.

## Objetivo

Pipeline neuroadaptativo (MVP):

`EEG -> features (focus/calm/gamma) -> threshold adaptativo -> HyperBitnet -> TRIBE`

## Estrutura

- `src/core/eeg_adapter.py`  
  Cálculo de score e estado adaptativo básico.
- `src/core/calibration.py`  
  Calibração de thresholds (`low/high`) por baseline do usuário.
- `src/core/hyperbitnet.py`  
  Estado dos nós da HyperBitnet.
- `src/core/fusion.py`  
  Fusão entre estado discreto e estado contínuo.
- `src/integration/tribe_adapter.py`  
  Tradução de vetor de intenção em comando de alto nível.
- `src/integration/neurosity_adapter.py`  
  Adapter para stream Neurosity (stub + mock).
- `src/realtime_loop.py`  
  Loop realtime com stream simulado.
- `src/run_realtime_neurosity.py`  
  Loop realtime com adapter Neurosity (mock por padrão).

---

## Quickstart

### 1) Criar ambiente virtual

```bash
python -m venv .venv
```

### 2) Ativar ambiente

**Linux/macOS**
```bash
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
.venv\Scripts\Activate.ps1
```

### 3) Instalar dependências

```bash
pip install -r requirements.txt
```

### 4) Rodar teste simples (MVP local)

```bash
python src/main.py
```

### 5) Rodar loop realtime simulado

```bash
python src/realtime_loop.py
```

### 6) Rodar adapter Neurosity (mock)

```bash
python src/run_realtime_neurosity.py
```

> No arquivo `src/run_realtime_neurosity.py`, o `use_mock_stream=True` está habilitado por padrão.

---

## Como funciona a calibração

1. O sistema coleta baseline em repouso (ex.: 8 segundos).
2. Calcula média e desvio padrão do score.
3. Define limiares adaptativos:
   - `low`: início de transição
   - `high`: intenção confirmada

Estados:
- `-1`: desconexão/ruído
- `0`: ambíguo/transição
- `1`: intenção confirmada

---

## Integração real com Neurosity (próximo passo)

No `src/integration/neurosity_adapter.py`:
- substituir os `TODO` pela autenticação/seleção de device do SDK real;
- assinar observables (`focus`, `calm`, `brainwaves`);
- mapear para o formato padrão:
  ```python
  {
    "focus": 0..1,
    "calm": 0..1,
    "gamma": 0..1,
    "timestamp": float
  }
  ```

---

## Aviso ético e de segurança

Este projeto é experimental e educacional.

- Não usar para diagnóstico médico.
- Não usar para decisões clínicas.
- Não usar para controle de dispositivos críticos sem validação formal e protocolos de segurança.

---

## Roadmap curto

- [ ] Integrar SDK real do Crown/Neurosity
- [ ] Adicionar persistência de sessão (logs/CSV)
- [ ] Treino por usuário para intenção específica (ex.: "start/confirm")
- [ ] Testes unitários do pipeline de decisão
- [ ] Modo online com visualização de score/estado
