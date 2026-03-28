# HIVQE Geometric Optimizer

<div align="center">
  <img src="../docs/logo_projeto.png" width="200" alt="UNIFEI Logo">

  <h2><b>HIVQE Geometric Optimizer</b></h2>

  <p>
    <b>Universidade Federal de Itajubá (UNIFEI)</b><br>
    <i>Pesquisador: Daniel A. Palma</i>
  </p>

  <div>
    <img src="https://img.shields.io/badge/Status-Em_Desenvolvimento-orange?style=for-the-badge" alt="Status">
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/Qiskit-6929C4?style=for-the-badge&logo=ibm&logoColor=white" alt="Qiskit">
    <img src="https://img.shields.io/badge/Licença-MIT-green?style=for-the-badge" alt="License">
  </div>
</div>

---

## 📌 Descrição

O **HIVQE Geometric Optimizer** é um projeto de pesquisa que explora a otimização geométrica de circuitos quânticos variacionais (VQE) por meio de técnicas híbridas clássico-quânticas. O objetivo central é reduzir a profundidade de circuitos e o número de parâmetros treináveis utilizando princípios geométricos e de simetria, acelerando a convergência do algoritmo VQE em hardware quântico real.

---

## 🏗️ Estrutura do Projeto

```
hivqe-geometric-optimizer/
├── src/                  # Código-fonte principal
│   ├── __init__.py
│   ├── ansatz.py         # Definição dos ansätze geométricos
│   ├── optimizer.py      # Otimizadores clássicos customizados
│   └── utils.py          # Utilitários gerais
├── tests/                # Testes unitários e de integração
│   ├── __init__.py
│   └── test_ansatz.py
├── notebooks/            # Jupyter Notebooks para experimentos e análises
│   └── 01_exploracao_inicial.ipynb  (a criar)
├── data/
│   ├── raw/              # Dados brutos (não versionados)
│   └── processed/        # Dados processados (não versionados)
├── docs/                 # Documentação técnica
│   └── .gitkeep
├── results/              # Resultados de simulações e benchmarks
│   └── .gitkeep
├── requirements.txt      # Dependências do projeto
└── README.md             # Este arquivo
```

---

## 🚀 Como Começar

### Pré-requisitos

- Python 3.10+
- `pip` atualizado

### Instalação

```bash
# Clone o repositório (se ainda não o fez)
git clone https://github.com/d2026014944-ux/hivqe-geometric-optimizer.git
cd hivqe-geometric-optimizer/hivqe-geometric-optimizer

# Crie e ative um ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
# .venv\Scripts\activate       # Windows

# Instale as dependências
pip install -r requirements.txt
```

### Executando os Testes

```bash
pytest tests/
```

---

## 🔬 Hipóteses e Objetivos

| # | Hipótese | Status |
|---|----------|--------|
| H1 | A parametrização geométrica reduz a dimensão do espaço de busca sem perda de expressividade | 🔄 Em investigação |
| H2 | Circuitos com simetria rotacional convergem mais rapidamente no COBYLA | 🔄 Em investigação |
| H3 | A abordagem híbrida supera o VQE padrão em hardware com ruído | 🔄 Em investigação |

---

## 📚 Tecnologias

- **[Qiskit](https://qiskit.org/)** — Framework principal para circuitos quânticos
- **[NVIDIA CUDA-Q](https://developer.nvidia.com/cuda-quantum)** — Simulação acelerada por GPU
- **[SciPy](https://scipy.org/)** — Otimizadores clássicos
- **[NumPy](https://numpy.org/)** — Álgebra linear
- **[Matplotlib](https://matplotlib.org/)** — Visualização de resultados

---

## 📄 Licença

Este projeto está licenciado sob a [MIT License](../metallic-mean-ansatz/LICENSE) — mesma licença do repositório pai.

---

<div align="center">
  <i>Projeto mantido por Daniel A. Palma — Programa Acadêmico UNIFEI</i>
</div>
