"""
Módulo de otimização de prompts
"""

import re
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class OptimizationResult:
    """Resultado da otimização de um prompt"""
    original_prompt: str
    optimized_prompt: str
    improvements: List[str]
    score_improvement: float
    metadata: Dict


class PromptOptimizer:
    """Otimizador de prompts usando várias técnicas"""
    
    def __init__(self):
        self.optimization_rules = self._load_optimization_rules()
    
    def _load_optimization_rules(self) -> List[Dict]:
        """Carrega regras de otimização"""
        return [
            {
                'name': 'add_context',
                'pattern': r'^(?!.*(?:contexto|context|considerando|levando em conta))',
                'replacement': "Considerando o contexto adequado, {text}",
                'description': 'Adiciona contexto quando ausente'
            },
            {
                'name': 'clarify_objective',
                'pattern': r'^(?!.*(?:objetivo|goal|meta|finalidade))',
                'replacement': "Com o objetivo de {text}, ",
                'description': 'Clarifica o objetivo'
            },
            {
                'name': 'add_constraints',
                'pattern': r'^(?!.*(?:restrições|constraints|limitações))',
                'replacement': "{text}, respeitando as restrições aplicáveis.",
                'description': 'Adiciona menção a restrições'
            },
            {
                'name': 'improve_specificity',
                'pattern': r'\b(coisa|item|elemento)\b',
                'replacement': 'elemento específico',
                'description': 'Melhora especificidade'
            }
        ]
    
    def calculate_prompt_score(self, prompt: str) -> float:
        """Calcula uma pontuação para o prompt (0-100)"""
        score = 0.0
        
        # Comprimento adequado (30%)
        length = len(prompt)
        if 50 <= length <= 500:
            score += 30
        elif 30 <= length <= 800:
            score += 20
        else:
            score += 10
        
        # Clareza (25%) - verifica se há palavras claras
        clarity_words = ['explique', 'descreva', 'analise', 'compare', 'crie', 'resolva']
        if any(word in prompt.lower() for word in clarity_words):
            score += 25
        else:
            score += 10
        
        # Especificidade (25%) - verifica detalhes
        specificity_indicators = ['como', 'porque', 'quando', 'onde', 'quanto', 'qual']
        specificity_count = sum(1 for indicator in specificity_indicators if indicator in prompt.lower())
        score += min(25, specificity_count * 5)
        
        # Estrutura (20%) - verifica se tem estrutura lógica
        if any(punct in prompt for punct in ['.', '?', '!']):
            score += 10
        if any(word in prompt.lower() for word in ['passo', 'etapa', 'primeiro', 'segundo']):
            score += 10
        
        return min(100, score)
    
    def optimize_for_clarity(self, prompt: str) -> Tuple[str, List[str]]:
        """Otimiza o prompt para maior clareza"""
        optimized = prompt
        improvements = []
        
        # Remove ambiguidades
        if re.search(r'\b(isso|este|isto)\b', prompt, re.IGNORECASE):
            optimized = re.sub(r'\b(isso|este|isto)\b', '[especifique o elemento]', optimized, flags=re.IGNORECASE)
            improvements.append('Removeu pronomes ambíguos')
        
        # Adiciona verbos de ação se ausentes
        action_verbs = ['explique', 'descreva', 'analise', 'compare', 'crie', 'resolva', 'liste']
        if not any(verb in prompt.lower() for verb in action_verbs):
            optimized = f"Por favor, {optimized}"
            improvements.append('Adicionou verbo de ação')
        
        return optimized, improvements
    
    def optimize_for_specificity(self, prompt: str) -> Tuple[str, List[str]]:
        """Otimiza o prompt para maior especificidade"""
        optimized = prompt
        improvements = []
        
        # Substitui termos genéricos
        generic_terms = {
            'coisa': 'elemento específico',
            'algo': 'algo específico',
            'algum': 'algum específico'
        }
        
        for generic, specific in generic_terms.items():
            if re.search(rf'\b{generic}\b', optimized, re.IGNORECASE):
                optimized = re.sub(rf'\b{generic}\b', specific, optimized, flags=re.IGNORECASE)
                improvements.append(f'Substituiu "{generic}" por "{specific}"')
        
        return optimized, improvements
    
    def optimize(self, prompt: str, strategies: List[str] = None) -> OptimizationResult:
        """Otimiza um prompt usando as estratégias especificadas"""
        if strategies is None:
            strategies = ['clarity', 'specificity']
        
        original_score = self.calculate_prompt_score(prompt)
        optimized = prompt
        all_improvements = []
        
        # Aplica estratégias de otimização
        if 'clarity' in strategies:
            optimized, improvements = self.optimize_for_clarity(optimized)
            all_improvements.extend(improvements)
        
        if 'specificity' in strategies:
            optimized, improvements = self.optimize_for_specificity(optimized)
            all_improvements.extend(improvements)
        
        # Aplica regras personalizadas
        for rule in self.optimization_rules:
            if re.search(rule['pattern'], optimized):
                old_optimized = optimized
                if '{text}' in rule['replacement']:
                    optimized = rule['replacement'].format(text=optimized)
                else:
                    optimized = re.sub(rule['pattern'], rule['replacement'], optimized)
                if old_optimized != optimized:
                    all_improvements.append(rule['description'])
        
        optimized_score = self.calculate_prompt_score(optimized)
        score_improvement = optimized_score - original_score
        
        return OptimizationResult(
            original_prompt=prompt,
            optimized_prompt=optimized,
            improvements=all_improvements,
            score_improvement=score_improvement,
            metadata={
                'original_score': original_score,
                'optimized_score': optimized_score,
                'strategies_used': strategies
            }
        )
