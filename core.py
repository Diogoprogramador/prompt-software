"""
Módulo principal de processamento de prompts
"""

import re
from typing import Dict, List, Optional, Union
from dataclasses import dataclass


@dataclass
class PromptResult:
    """Resultado do processamento de um prompt"""
    original_prompt: str
    processed_prompt: str
    metadata: Dict
    success: bool
    errors: List[str]


class PromptProcessor:
    """Classe principal para processamento de prompts"""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.clean_rules = self.config.get('clean_rules', [])
        self.enhancement_rules = self.config.get('enhancement_rules', [])
    
    def clean_prompt(self, prompt: str) -> str:
        """Limpa e normaliza o prompt"""
        # Remove espaços extras
        cleaned = re.sub(r'\s+', ' ', prompt.strip())
        
        # Remove caracteres especiais indesejados
        cleaned = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)]', '', cleaned)
        
        # Aplica regras personalizadas
        for rule in self.clean_rules:
            cleaned = re.sub(rule['pattern'], rule['replacement'], cleaned)
        
        return cleaned
    
    def enhance_prompt(self, prompt: str) -> str:
        """Melhora o prompt com base nas regras de enhancement"""
        enhanced = prompt
        
        # Adiciona contexto se necessário
        if not any(word in enhanced.lower() for word in ['por favor', 'please', 'ajuda']):
            enhanced = f"Por favor, {enhanced}"
        
        # Aplica regras personalizadas
        for rule in self.enhancement_rules:
            enhanced = re.sub(rule['pattern'], rule['replacement'], enhanced)
        
        return enhanced
    
    def process(self, prompt: str) -> PromptResult:
        """Processa um prompt completo"""
        try:
            cleaned = self.clean_prompt(prompt)
            enhanced = self.enhance_prompt(cleaned)
            
            return PromptResult(
                original_prompt=prompt,
                processed_prompt=enhanced,
                metadata={
                    'original_length': len(prompt),
                    'processed_length': len(enhanced),
                    'cleaning_applied': prompt != cleaned,
                    'enhancement_applied': cleaned != enhanced
                },
                success=True,
                errors=[]
            )
        except Exception as e:
            return PromptResult(
                original_prompt=prompt,
                processed_prompt=prompt,
                metadata={},
                success=False,
                errors=[str(e)]
            )


class PromptValidator:
    """Validador de prompts"""
    
    def __init__(self, min_length: int = 10, max_length: int = 1000):
        self.min_length = min_length
        self.max_length = max_length
    
    def validate(self, prompt: str) -> Dict[str, Union[bool, List[str]]]:
        """Valida um prompt e retorna resultados"""
        errors = []
        warnings = []
        
        # Verifica comprimento
        if len(prompt) < self.min_length:
            errors.append(f"Prompt muito curto (mínimo: {self.min_length} caracteres)")
        
        if len(prompt) > self.max_length:
            warnings.append(f"Prompt muito longo (máximo recomendado: {self.max_length} caracteres)")
        
        # Verifica conteúdo
        if not any(c.isalpha() for c in prompt):
            errors.append("Prompt deve conter letras")
        
        # Verifica palavras-chave comuns
        common_words = ['o', 'a', 'os', 'as', 'de', 'do', 'da', 'em', 'para']
        words = prompt.lower().split()
        if all(word in common_words for word in words[:5]):
            warnings.append("Prompt pode ser muito genérico")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }
