"""
Testes para o módulo core
"""

import pytest
from src.prompt_software.core import PromptProcessor, PromptValidator, PromptResult


class TestPromptProcessor:
    """Testes para a classe PromptProcessor"""
    
    def setup_method(self):
        """Setup para cada teste"""
        self.processor = PromptProcessor()
    
    def test_clean_prompt_basic(self):
        """Teste básico de limpeza de prompt"""
        prompt = "  Me   ajuda   com   código  python  "
        cleaned = self.processor.clean_prompt(prompt)
        assert cleaned == "Me ajuda com código python"
    
    def test_clean_prompt_special_chars(self):
        """Teste de remoção de caracteres especiais"""
        prompt = "Me ajuda @#$% com código"
        cleaned = self.processor.clean_prompt(prompt)
        assert cleaned == "Me ajuda com código"
    
    def test_enhance_prompt_basic(self):
        """Teste básico de enhancement"""
        prompt = "explique machine learning"
        enhanced = self.processor.enhance_prompt(prompt)
        assert enhanced == "Por favor, explique machine learning"
    
    def test_enhance_prompt_already_polite(self):
        """Teste quando prompt já é educado"""
        prompt = "Por favor, explique machine learning"
        enhanced = self.processor.enhance_prompt(prompt)
        assert enhanced == "Por favor, explique machine learning"
    
    def test_process_success(self):
        """Teste de processamento bem-sucedido"""
        prompt = "  me ajuda com python  "
        result = self.processor.process(prompt)
        
        assert isinstance(result, PromptResult)
        assert result.success is True
        assert len(result.errors) == 0
        assert result.processed_prompt == "Por favor, me ajuda com python"
        assert result.metadata['cleaning_applied'] is True
    
    def test_process_with_config(self):
        """Teste de processamento com configuração personalizada"""
        config = {
            'clean_rules': [
                {'pattern': r'\s+', 'replacement': '_'}
            ],
            'enhancement_rules': [
                {'pattern': r'.*', 'replacement': lambda x: f"IMPORTANTE: {x}"}
            ]
        }
        processor = PromptProcessor(config)
        result = processor.process("me ajuda")
        
        assert "IMPORTANTE:" in result.processed_prompt


class TestPromptValidator:
    """Testes para a classe PromptValidator"""
    
    def setup_method(self):
        """Setup para cada teste"""
        self.validator = PromptValidator(min_length=10, max_length=100)
    
    def test_validate_good_prompt(self):
        """Teste de validação de prompt bom"""
        prompt = "Por favor, explique como funciona a fotossíntese em detalhes"
        result = self.validator.validate(prompt)
        
        assert result['valid'] is True
        assert len(result['errors']) == 0
    
    def test_validate_too_short(self):
        """Teste de prompt muito curto"""
        prompt = "Oi"
        result = self.validator.validate(prompt)
        
        assert result['valid'] is False
        assert any("muito curto" in error for error in result['errors'])
    
    def test_validate_too_long(self):
        """Teste de prompt muito longo"""
        prompt = "a" * 150
        result = self.validator.validate(prompt)
        
        assert result['valid'] is True  # Apenas warning
        assert len(result['warnings']) > 0
        assert any("muito longo" in warning for warning in result['warnings'])
    
    def test_validate_no_letters(self):
        """Teste de prompt sem letras"""
        prompt = "12345 !@#$%"
        result = self.validator.validate(prompt)
        
        assert result['valid'] is False
        assert any("deve conter letras" in error for error in result['errors'])
    
    def test_validate_generic_prompt(self):
        """Teste de prompt muito genérico"""
        prompt = "O a de do em para"
        result = self.validator.validate(prompt)
        
        assert len(result['warnings']) > 0
        assert any("genérico" in warning for warning in result['warnings'])


class TestPromptResult:
    """Testes para a classe PromptResult"""
    
    def test_prompt_result_creation(self):
        """Teste de criação de PromptResult"""
        result = PromptResult(
            original_prompt="original",
            processed_prompt="processado",
            metadata={"test": "value"},
            success=True,
            errors=[]
        )
        
        assert result.original_prompt == "original"
        assert result.processed_prompt == "processado"
        assert result.success is True
        assert len(result.errors) == 0
        assert result.metadata["test"] == "value"
    
    def test_prompt_result_failure(self):
        """Teste de PromptResult com falha"""
        result = PromptResult(
            original_prompt="original",
            processed_prompt="original",
            metadata={},
            success=False,
            errors=["Erro de teste"]
        )
        
        assert result.success is False
        assert len(result.errors) == 1
        assert result.errors[0] == "Erro de teste"
