<div align="center">
  <img src="./docs/logo_projeto.png" width="200" alt="UNIFEI Logo">
  <h1>HIVQE Geometric Optimizer</h1>
  <p><b>Resumo do Projeto — Universidade Federal de Itajubá (UNIFEI)</b><br>
  Ciência de Dados Aplicada · Pesquisador: Daniel A. Palma</p>
</div>

---

## 1. Contexto

O **HIVQE Geometric Optimizer** é um monorepo acadêmico vinculado ao programa de **Ciência de Dados Aplicada da UNIFEI**, iniciado em março de 2026. Ele reúne pesquisas na fronteira entre computação quântica, neurociência computacional e criptoanálise, com foco no desenvolvimento de algoritmos híbridos quantum-clássicos.

O nome do repositório reflete o eixo central da pesquisa: um **VQE (Variational Quantum Eigensolver) Híbrido** cujo diferencial é o uso de **geometria** (topologia Borromeana e constantes irracionais — Médias Metálicas) como princípio de otimização de circuitos quânticos.

---

## 2. Objetivo Principal

Propor, implementar e validar um **Ansatz quântico inédito** — o **M²QA (Metallic Mean Quantum Ansatz)** — que combina:

- **Topologia de Borromeo** no emaranhamento de qubits (estrutura de 3-partidas que protege contra decoerência e erros locais).
- **Razão Prateada** (δ_S = 1 + √2) como base de parametrização dos ângulos de rotação, visando escapar de *Barren Plateaus* e mínimos locais acidentais nos VQEs.

**Aplicação prioritária:** simulação quântica do sítio ativo di-Zinco da metaloenzima **NDM-1** (responsável pela resistência a antibióticos carbapenêmicos) para descoberta de inibidores moleculares.

**Visão de longo prazo:** gerar candidatas moleculares capazes de bloquear o sistema olfativo do *Aedes aegypti*, vetor da Dengue/Zika/Chikungunya, validadas por um *Digital Twin* neural do inseto (*AedesTwin*).

---

## 3. Sub-Projetos

### 3.1 Project M²QA — Metallic Mean Quantum Ansatz
> **Diretório:** `metallic-mean-ansatz/`

**Objetivo:** Investigar a sinergia entre Topologia Quântica e Teoria dos Números para melhorar a convergência de VQEs em hardware NISQ.

**Hipótese central:** A combinação topologia Borromeana + Razão Prateada (δ_S) produz convergência significativamente mais rápida e com maior fidelidade que inicializações aleatórias ou baseadas na Razão Áurea (φ).

**Status:** Implementação do motor quântico e validação da hipótese em curso.

**Tecnologias:** Python 3.10+, Qiskit, NVIDIA CUDA-Q, PySCF, SciPy, IBM Quantum Runtime.

---

### 3.2 Decodificação Cerebral com fMRI e Stable Diffusion
> **Diretório:** `fmri-brain-decoding/`

**Objetivo:** Traduzir sinais cerebrais BOLD (capturados por fMRI) em representações no espaço latente do CLIP e reconstruir visualmente os estímulos percebidos via Stable Diffusion.

**Pipeline:**
1. Sinais fMRI (NSD Dataset) → Modelo Ridge/MLP → Vetor CLIP previsto.
2. Vetor CLIP → Stable Diffusion (Diffusers/HuggingFace) → Imagem reconstruída.

**Status:** Estruturação inicial / levantamento de datasets.

**Tecnologias:** Python, PyTorch, NiLearn, Diffusers (HuggingFace), Google Colab Pro (A100/V100).

---

### 3.3 Ouroboros — Criptoanálise Quântica (SHA-256)
> **Diretório:** `ouroboros-crypto-analysis/`

**Objetivo:** Explorar o espaço de *pre-images* da função hash SHA-256 utilizando circuitos quânticos (Scout Pentagram) integrados a um motor de mutação clássico, com testes em QPU IBM Torino.

**Status:** Validação de pre-images / benchmark no IBM Torino.

**Tecnologias:** Python, Qiskit, IBM Quantum Runtime.

---

## 4. Estrutura de Arquivos

```
hivqe-geometric-optimizer/
│
├── README.md                        # Página principal do monorepo
├── SUMMARY.md                       # Este documento
├── atualiza_repositorio_api.ps1     # Script PowerShell de automação GitHub
│
├── docs/                            # Assets globais (logos, PDFs acadêmicos)
│   ├── logo_projeto.png
│   ├── arquitetura.png
│   ├── M2QA_PAPER_DRAFT.pdf
│   └── PROJETO_IC_NDM1.pdf
│
├── metallic-mean-ansatz/            # Projeto M²QA (núcleo do repositório)
│   ├── README.md
│   ├── MANIFESTO.md                 # Fundamentação científica do projeto
│   ├── CLAUDE.MD                    # Diretrizes de desenvolvimento
│   ├── LICENSE                      # MIT
│   ├── requirements-dev.txt
│   ├── docker-compose.yml
│   │
│   ├── src/                         # Código-fonte principal
│   │   ├── m2qa_ansatz.py           # Classe M2QA_Ansatz: circuito com topologia Borromeana
│   │   ├── quantum_engine.py        # QuantumEngine: Hamiltoniano F_μν + estimador Qiskit
│   │   ├── classical_mitigator.py   # Mitigação clássica de erros (janela deslizante)
│   │   ├── orchestrator.py          # Loop híbrido quantum-clássico (Orchestrator)
│   │   ├── ndm1_active_site.py      # Sítio ativo NDM-1 (alvo molecular)
│   │   └── __init__.py
│   │
│   ├── tests/                       # Suite TDD
│   │   ├── test_m2qa_ansatz.py
│   │   ├── test_quantum_engine.py
│   │   ├── test_orchestrator.py
│   │   ├── test_mitigator.py
│   │   ├── test_dashboard.py
│   │   └── test_smoke.py
│   │
│   ├── dashboard/                   # Visualização em tempo real
│   │   ├── index.html               # Dashboard HTML/JS
│   │   ├── live_vqe.py              # Servidor de dados ao vivo
│   │   ├── serve.py
│   │   ├── run_demo.py
│   │   ├── live_data.json           # Estado atual da otimização
│   │   └── v2/                      # Versão híbrida do dashboard
│   │
│   ├── benchmarks/
│   │   └── run_ibm_marathon.py      # Benchmark na QPU IBM Torino
│   │
│   ├── results/
│   │   ├── live_data.json
│   │   └── maratona_ouroboros_ibm.png
│   │
│   ├── docs/                        # Documentação técnica detalhada
│   │   ├── 01_whitepaper_ansatz.md
│   │   ├── 02_data_dictionary_connectome.md
│   │   ├── 03_tdd_test_suite_matrix.md
│   │   ├── 04_digital_ethics_governance.md
│   │   ├── 05_hardware_benchmarking.md
│   │   ├── 06_biological_dataset_spec.md
│   │   ├── 07_tdd_strategy_pseudocode.md
│   │   ├── 08_simulation_pipeline.md
│   │   ├── 09_architecture_diagrams.md
│   │   ├── M2QA_PAPER_DRAFT.md      # Draft do artigo científico
│   │   ├── M2QA_TECHNICAL_SPEC.md
│   │   └── PROJETO_IC_NDM1.md       # Projeto de Iniciação Científica
│   │
│   └── packages/
│       └── connectome-core/         # Pacote auxiliar (parser de conectoma)
│
├── fmri-brain-decoding/             # Projeto fMRI
│   ├── README.md
│   ├── roteiro_estudos.md
│   └── src/
│       └── data_preprocessing.py
│
└── ouroboros-crypto-analysis/       # Projeto Ouroboros
    └── README.md
```

---

## 5. Componentes de Código Implementados

| Módulo | Arquivo | Função |
| :--- | :--- | :--- |
| **M2QA_Ansatz** | `src/m2qa_ansatz.py` | Gera circuito quântico com entrelacamento Borromeano cíclico e ângulos inicializados pela série de Pell (Razão Prateada δ_S). |
| **QuantumEngine** | `src/quantum_engine.py` | Constrói o Hamiltoniano F_μν (termos Z e X), avalia energia via `StatevectorEstimator` do Qiskit. Inicialização pelos ângulos de Weyl (Razão Áurea Φ). |
| **ClassicalMitigator** | `src/classical_mitigator.py` | Filtra ruído quântico com janela deslizante e detecta convergência por regressão linear. |
| **Orchestrator** | `src/orchestrator.py` | Gerencia o loop híbrido (Engine → Mitigator → JSON → convergência), persiste dados em `live_data.json` a cada época. |
| **NDM-1 Active Site** | `src/ndm1_active_site.py` | Modela o sítio ativo di-Zinco da metaloenzima NDM-1 para simulação molecular. |
| **Dashboard** | `dashboard/` | Interface HTML+Python para visualização ao vivo da convergência VQE. |

---

## 6. Metodologia: TDD como Método Científico

O projeto adota **Test-Driven Development** como equivalente computacional do método científico:

| Fase TDD | Equivalência Científica |
| :--- | :--- |
| 🔴 Red — teste falha | Formulação da hipótese |
| 🟢 Green — teste passa | Confirmação experimental |
| 🔄 Refactor | Revisão por pares |

Todos os módulos em `src/` possuem testes correspondentes em `tests/`, garantindo reprodutibilidade.

---

## 7. Referências Científicas Principais

- Peruzzo et al. (2014) — Fundação teórica do VQE.
- McClean et al. (2018) — Identificação de Barren Plateaus.
- Kandala et al. (2017) — Ansatz hardware-efficient (base de comparação).
- FlyWire Consortium (2024) — Conectoma do *Drosophila* (proxy para AedesTwin).
- Takagi & Nishimoto (2023) — Reconstrução de imagens a partir de atividade cerebral via difusão latente.

---

<div align="center">
  <i>Universidade Federal de Itajubá (UNIFEI) · Ciência de Dados Aplicada · 2026</i><br>
  <b>Daniel A. Palma</b> — Pesquisador Principal
</div>
