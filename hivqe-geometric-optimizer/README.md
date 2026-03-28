# HIVQE Geometric Optimizer

Otimizador geométrico híbrido para Variational Quantum Eigensolvers (VQE), integrando parametrizações baseadas em médias metálicas e topologia quântica para mitigar barreira de gradiente e acelerar convergência em simulações de sistemas fortemente correlacionados.

---

## 🎯 Objetivo

Desenvolver e validar um otimizador de ansatz quântico que utiliza geometria diferencial e números metálicos (Razão Áurea, Razão Prateada) para:

- Reduzir o número de iterações do loop VQE clássico-quântico.
- Mitigar o fenômeno de *barren plateaus* em circuitos parametrizados profundos.
- Aplicar em sistemas moleculares de interesse (ex.: metaloenzima NDM-1).

---

## 📂 Estrutura

```
hivqe-geometric-optimizer/
├── src/                  # Código-fonte principal
│   └── __init__.py
├── tests/                # Testes unitários e de integração
│   └── __init__.py
├── docs/                 # Documentação técnica e diagramas
├── results/              # Resultados de experimentos e benchmarks
├── requirements.txt      # Dependências Python
└── README.md
```

---

## 🛠️ Stack

- **Python 3.10+**
- **Qiskit / NVIDIA CUDA-Q** — modelagem de circuitos quânticos
- **SciPy / NumPy** — otimização clássica e álgebra linear
- **PySCF** — cálculos de estrutura eletrônica molecular
- **Matplotlib / Plotly** — visualização de paisagens de energia e convergência

---

## 🚀 Quickstart

```bash
# 1. Criar e ativar ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\Activate.ps1  # Windows (PowerShell)

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Executar testes
pytest tests/
```

---

## 📊 Status

- [ ] Levantamento bibliográfico de otimizadores geométricos para VQE
- [ ] Implementação do ansatz base com parametrização por médias metálicas
- [ ] Benchmark contra COBYLA, SPSA e Adam clássicos
- [ ] Validação em hamiltoniano molecular (H₂, LiH, NDM-1)
- [ ] Artigo / relatório técnico

---

## ⚠️ Aviso

Este projeto é experimental e acadêmico. Resultados não foram publicados nem revisados por pares. Não use para fins críticos sem validação formal.
