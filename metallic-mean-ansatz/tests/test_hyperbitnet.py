"""
Testes do módulo hyperbitnet.

Validam:
- bitnet_efficient_matrix: forma, valores e base BitNet
- HyperBitnet: criação de nós/arestas, atualização de estado
- hyperbitnet_matrix_fusion: fusão correta e validação de dimensão
"""

import numpy as np
import pytest

from src.hyperbitnet import (
    BITNET_BASE,
    HyperBitnet,
    bitnet_efficient_matrix,
    hyperbitnet_matrix_fusion,
)


class TestBitnetEfficientMatrix:
    """Testes para bitnet_efficient_matrix."""

    def test_output_shape(self):
        """A matriz deve ter shape (size, size)."""
        size = 5
        matrix = bitnet_efficient_matrix(size)
        assert matrix.shape == (size, size)

    def test_element_values_match_formula(self):
        """O elemento [i, j] deve ser base^(i*size + j)."""
        size = 3
        base = BITNET_BASE
        matrix = bitnet_efficient_matrix(size, base=base)
        for i in range(size):
            for j in range(size):
                expected = base ** (i * size + j)
                assert np.isclose(matrix[i, j], expected)

    def test_first_element_is_one(self):
        """[0, 0] = base^0 = 1.0."""
        matrix = bitnet_efficient_matrix(4)
        assert np.isclose(matrix[0, 0], 1.0)

    def test_custom_base(self):
        """A base pode ser substituída por outro valor."""
        size = 2
        base = 2.0
        matrix = bitnet_efficient_matrix(size, base=base)
        assert np.isclose(matrix[0, 1], 2.0)   # base^1
        assert np.isclose(matrix[1, 0], 4.0)   # base^2
        assert np.isclose(matrix[1, 1], 8.0)   # base^3


class TestHyperBitnetInitialization:
    """Testes de inicialização da classe HyperBitnet."""

    def test_correct_number_of_nodes(self):
        """O grafo deve conter exatamente num_nodes nós."""
        hb = HyperBitnet(10)
        assert len(hb.graph.nodes()) == 10

    def test_states_are_binary(self):
        """Todos os estados clássicos devem ser 0 ou 1."""
        hb = HyperBitnet(10)
        for state in hb.states.values():
            assert state in (0, 1)

    def test_quantum_states_in_range(self):
        """Todos os estados quânticos devem estar em [0, 1)."""
        hb = HyperBitnet(10)
        for qs in hb.quantum_states.values():
            assert 0.0 <= qs < 1.0

    def test_no_edges_on_init(self):
        """Recém-criado, o grafo não deve ter arestas."""
        hb = HyperBitnet(5)
        assert len(hb.graph.edges()) == 0


class TestHyperBitnetConnectivity:
    """Testes para connect_quantum_nodes."""

    def test_edges_are_added(self):
        """Deve adicionar arestas ao grafo."""
        hb = HyperBitnet(10)
        hb.connect_quantum_nodes(5)
        assert len(hb.graph.edges()) > 0

    def test_edge_weights_in_range(self):
        """Os pesos das arestas devem estar em [0, 1)."""
        hb = HyperBitnet(10)
        hb.connect_quantum_nodes(15)
        for _, _, data in hb.graph.edges(data=True):
            assert 0.0 <= data["weight"] < 1.0


class TestHyperBitnetSimulation:
    """Testes para run_quantum_simulation e update_node_state."""

    def test_simulation_runs_without_error(self):
        """A simulação deve ser executada sem lançar exceções."""
        hb = HyperBitnet(6)
        hb.connect_quantum_nodes(10)
        hb.run_quantum_simulation(5)

    def test_states_remain_binary_after_simulation(self):
        """Os estados clássicos devem permanecer em {0, 1} após simulação."""
        hb = HyperBitnet(8)
        hb.connect_quantum_nodes(12)
        hb.run_quantum_simulation(10)
        for state in hb.states.values():
            assert state in (0, 1)

    def test_quantum_states_are_finite_after_simulation(self):
        """Os estados quânticos devem ser finitos após a simulação."""
        hb = HyperBitnet(8)
        hb.connect_quantum_nodes(12)
        hb.run_quantum_simulation(10)
        for qs in hb.quantum_states.values():
            assert np.isfinite(qs)

    def test_isolated_node_state_unchanged(self):
        """Um nó sem vizinhos não deve ter seu estado alterado."""
        hb = HyperBitnet(3)
        # Não conecta nenhuma aresta — todos os nós são isolados.
        original_states = dict(hb.states)
        original_qs = dict(hb.quantum_states)
        hb.run_quantum_simulation(5)
        assert hb.states == original_states
        assert hb.quantum_states == original_qs


class TestHyperBitnetFusion:
    """Testes para hyperbitnet_matrix_fusion."""

    def test_fusion_output_shape(self):
        """A matriz de fusão deve ter o mesmo shape da bit_matrix."""
        size = 5
        hb = HyperBitnet(size)
        hb.connect_quantum_nodes(8)
        hb.run_quantum_simulation(3)
        bit_matrix = bitnet_efficient_matrix(size)
        result = hyperbitnet_matrix_fusion(hb, bit_matrix)
        assert result.shape == (size, size)

    def test_fusion_is_zero_where_no_edge(self):
        """Posições sem aresta devem ser zero na matriz de fusão."""
        size = 4
        hb = HyperBitnet(size)
        # Adicionamos apenas uma aresta conhecida: 0 → 1
        hb.graph.add_edge(0, 1, weight=0.5)
        bit_matrix = bitnet_efficient_matrix(size)
        result = hyperbitnet_matrix_fusion(hb, bit_matrix)

        for i in range(size):
            for j in range(size):
                if not hb.graph.has_edge(i, j):
                    assert result[i, j] == 0.0

    def test_fusion_raises_on_size_mismatch(self):
        """Deve lançar ValueError se dimensões não coincidirem."""
        hb = HyperBitnet(5)
        hb.connect_quantum_nodes(4)
        bit_matrix = bitnet_efficient_matrix(10)  # tamanho errado
        with pytest.raises(ValueError):
            hyperbitnet_matrix_fusion(hb, bit_matrix)

    def test_fusion_nonzero_where_both_states_active(self):
        """Se ambos os nós têm estado=1, a fusão deve ser não-nula na aresta."""
        size = 3
        hb = HyperBitnet(size)
        # Forçamos estado e estados quânticos conhecidos
        hb.states = {0: 1, 1: 1, 2: 0}
        hb.quantum_states = {0: 0.8, 1: 0.6, 2: 0.5}
        hb.graph.add_edge(0, 1, weight=0.9)
        bit_matrix = bitnet_efficient_matrix(size)
        result = hyperbitnet_matrix_fusion(hb, bit_matrix)

        # Posição (0, 1) deve ser não-nula
        assert result[0, 1] > 0.0

    def test_fusion_zero_where_one_state_inactive(self):
        """Se um dos nós tem estado=0, a fusão deve ser zero mesmo com aresta."""
        size = 3
        hb = HyperBitnet(size)
        hb.states = {0: 1, 1: 0, 2: 1}
        hb.quantum_states = {0: 0.9, 1: 0.7, 2: 0.5}
        hb.graph.add_edge(0, 1, weight=0.8)
        bit_matrix = bitnet_efficient_matrix(size)
        result = hyperbitnet_matrix_fusion(hb, bit_matrix)

        # Nó 1 tem estado=0, portanto posição (0, 1) deve ser zero
        assert result[0, 1] == 0.0
