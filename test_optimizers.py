"""
Testes para o módulo optimizers
"""

import pytest
from src.prompt_software.optimizers import PromptOptimizer, OptimizationResult


class TestPromptOptimizer:
    """Testes para a classe PromptOptimizer"""
    
    def setup_method(self):
        """Setup para cada teste"""
        self.optimizer = PromptOptimizer()
    
    def test_calculate_prompt_score_good(self):
        """Teste cálculo de score para bom prompt"""
        prompt = "Por favor, explique como funciona a fotossíntese em plantas, detalhando o processo e as etapas envolvidas."
        score = self.optimizer.calculate_prompt_score(prompt)
        
        assert score >= 70  # Bom prompt deve ter score alto
        assert score <= 100
    
    def test_calculate_prompt_score_poor(self):
        """Teste cálculo de score para prompt ruim"""
        prompt = "ajuda"
        score = self.optimizer.calculate_prompt_score(prompt)
        
        assert score < 50  # Prompt ruim deve ter score baixo
    
    def test_calculate_prompt_score_very_long(self):
        """Teste cálculo de score para prompt muito longo"""
        prompt = "a" * 1000
        score = self.optimizer.calculate_prompt_score(prompt)
        
        assert score < 70  # Prompt muito longo perde pontos
    
    def test_optimize_for_clarity(self):
        """Teste otimização para clareza"""
        prompt = "me ajuda com isso"
        optimized, improvements = self.optimizer.optimize_for_clarity(prompt)
        
        assert len(improvements) > 0
        assert "Por favor" in optimized
        assert "[especifique o elemento]" in optimized
    
    def test_optimize_for_clarity_already_clear(self):
        """Teste otimização quando prompt já é claro"""
        prompt = "Por favor, explique como funciona Python"
        optimized, improvements = self.optimizer.optimize_for_clarity(prompt)
        
        # Não deve adicionar "Por favor" novamente
        assert optimized.count("Por favor") == 1
    
    def test_optimize_for_specificity(self):
        """Teste otimização para especificidade"""
        prompt = "me ajuda com essa coisa"
        optimized, improvements = self.optimizer.optimize_for_specificity(prompt)
        
        assert len(improvements) > 0
        assert "elemento específico" in optimized
        assert "coisa" not in optimized
    
    def test_optimize_for_specificity_already_specific(self):
        """Teste otimização quando prompt já é específico"""
        prompt = "me ajuda com função Python"
        optimized, improvements = self.optimizer.optimize_for_specificity(prompt)
        
        # Não deve ter melhorias de especificidade
        specificity_improvements = [imp for imp in improvements if "Substituiu" in imp]
        assert len(specificity_improvements) == 0
    
    def test_optimize_default_strategies(self):
        """Teste otimização com estratégias padrão"""
        prompt = "me ajuda com isso"
        result = self.optimizer.optimize(prompt)
        
        assert isinstance(result, OptimizationResult)
        assert result.original_prompt == prompt
        assert result.optimized_prompt != prompt
        assert len(result.improvements) > 0
        assert result.score_improvement > 0
    
    def test_optimize_specific_strategies(self):
        """Teste otimização com estratégias específicas"""
        prompt = "me ajuda com isso"
        result = self.optimizer.optimize(prompt, strategies=['clarity'])
        
        assert result.metadata['strategies_used'] == ['clarity']
        assert len(result.improvements) > 0
    
    def test_optimize_no_improvement_needed(self):
        """Teste otimização quando não há melhorias necessárias"""
        prompt = "Por favor, explique detalhadamente como funciona a fotossíntese nas plantas"
        result = self.optimizer.optimize(prompt)
        
        # Pode não ter melhorias significativas
        assert isinstance(result, OptimizationResult)
        assert result.optimized_prompt == prompt or len(result.improvements) == 0
    
    def test_optimization_result_structure(self):
        """Teste estrutura do resultado de otimização"""
        prompt = "teste prompt"
        result = self.optimizer.optimize(prompt)
        
        assert hasattr(result, 'original_prompt')
        assert hasattr(result, 'optimized_prompt')
        assert hasattr(result, 'improvements')
        assert hasattr(result, 'score_improvement')
        assert hasattr(result, 'metadata')
        
        assert isinstance(result.improvements, list)
        assert isinstance(result.score_improvement, (int, float))
        assert isinstance(result.metadata, dict)
    
    def test_score_improvement_calculation(self):
        """Teste cálculo de melhoria no score"""
        prompt = "ajuda"
        result = self.optimizer.optimize(prompt)
        
        original_score = result.metadata['original_score']
        optimized_score = result.metadata['optimized_score']
        
        assert result.score_improvement == optimized_score - original_score
        assert optimized_score >= original_score
    
    def test_optimization_with_empty_prompt(self):
        """Teste otimização com prompt vazio"""
        prompt = ""
        result = self.optimizer.optimize(prompt)
        
        assert isinstance(result, OptimizationResult)
        # Prompt vazio deve ter score muito baixo
        assert result.metadata['original_score'] < 30
