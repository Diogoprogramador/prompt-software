"""
Testes para o módulo templates
"""

import pytest
from src.prompt_software.templates import PromptTemplate


class TestPromptTemplate:
    """Testes para a classe PromptTemplate"""
    
    def setup_method(self):
        """Setup para cada teste"""
        self.templates = PromptTemplate()
    
    def test_default_templates_loaded(self):
        """Teste se templates padrão foram carregados"""
        template_names = self.templates.list_templates()
        expected_templates = [
            'question', 'task', 'explanation', 'comparison',
            'creative', 'analysis', 'troubleshooting', 'learning', 'code', 'review'
        ]
        
        for template in expected_templates:
            assert template in template_names
    
    def test_get_existing_template(self):
        """Teste obter template existente"""
        template = self.templates.get_template('question')
        assert 'question' in template
        assert '{question}' in template
    
    def test_get_nonexistent_template(self):
        """Teste obter template inexistente"""
        with pytest.raises(ValueError, match="Template 'nonexistent' não encontrado"):
            self.templates.get_template('nonexistent')
    
    def test_add_template(self):
        """Teste adicionar novo template"""
        new_template = "Crie {content} no estilo {style}"
        self.templates.add_template('custom', new_template)
        
        retrieved = self.templates.get_template('custom')
        assert retrieved == new_template
        assert 'custom' in self.templates.list_templates()
    
    def test_render_template(self):
        """Teste renderização de template"""
        result = self.templates.render(
            'question',
            question="Como funciona Python?"
        )
        
        expected = "Por favor, responda à seguinte pergunta: Como funciona Python?"
        assert result == expected
    
    def test_render_template_multiple_vars(self):
        """Teste renderização com múltiplas variáveis"""
        result = self.templates.render(
            'task',
            task="analisar dados",
            parameters="usando pandas"
        )
        
        assert "analisar dados" in result
        assert "usando pandas" in result
    
    def test_render_template_missing_var(self):
        """Teste renderização com variável faltante"""
        result = self.templates.render('question')
        # Template deve usar safe_substitute, não deve quebrar
        assert '{question}' in result
    
    def test_validate_good_template(self):
        """Teste validação de template correto"""
        result = self.templates.validate_template("Crie {content} no estilo {style}")
        assert result['valid'] is True
        assert len(result['errors']) == 0
    
    def test_validate_bad_template(self):
        """Teste validação de template incorreto"""
        result = self.templates.validate_template("Crie {content")
        assert result['valid'] is False
        assert len(result['errors']) > 0
    
    def test_get_template_variables(self):
        """Teste extração de variáveis do template"""
        variables = self.templates.get_template_variables('task')
        expected_vars = ['task', 'parameters']
        
        for var in expected_vars:
            assert var in variables
    
    def test_render_code_template(self):
        """Teste renderização de template de código"""
        result = self.templates.render(
            'code',
            language="Python",
            description="função para calcular fibonacci"
        )
        
        assert "Python" in result
        assert "função para calcular fibonacci" in result
    
    def test_render_comparison_template(self):
        """Teste renderização de template de comparação"""
        result = self.templates.render(
            'comparison',
            item1="Python",
            item2="JavaScript",
            aspects="performance, sintaxe"
        )
        
        assert "Python" in result
        assert "JavaScript" in result
        assert "performance, sintaxe" in result
