"""
Módulo de templates de prompts
"""

from typing import Dict, Any, List
from string import Template


class PromptTemplate:
    """Gerenciador de templates de prompts"""
    
    def __init__(self):
        self.templates: Dict[str, str] = {}
        self.load_default_templates()
    
    def load_default_templates(self):
        """Carrega templates padrão"""
        self.templates = {
            'question': 'Por favor, responda à seguinte pergunta: {question}',
            'task': 'Por favor, realize a seguinte tarefa: {task} com os seguintes parâmetros: {parameters}',
            'explanation': 'Explique de forma detalhada: {topic}',
            'comparison': 'Compare {item1} com {item2} considerando os seguintes aspectos: {aspects}',
            'creative': 'Crie algo criativo sobre: {theme} no estilo: {style}',
            'analysis': 'Analise {subject} sob a perspectiva de {perspective}',
            'troubleshooting': 'Ajude a resolver o seguinte problema: {problem} Descreva os sintomas: {symptoms}',
            'learning': 'Ensine-me sobre {subject} no nível {level}',
            'code': 'Escreva código em {language} para: {description}',
            'review': 'Revise e melhore o seguinte texto: {text} focando em: {focus_areas}'
        }
    
    def add_template(self, name: str, template: str):
        """Adiciona um novo template"""
        self.templates[name] = template
    
    def get_template(self, name: str) -> str:
        """Retorna um template específico"""
        if name not in self.templates:
            raise ValueError(f"Template '{name}' não encontrado")
        return self.templates[name]
    
    def render(self, template_name: str, **kwargs) -> str:
        """Renderiza um template com os parâmetros fornecidos"""
        template_str = self.get_template(template_name)
        template = Template(template_str)
        return template.safe_substitute(**kwargs)
    
    def list_templates(self) -> List[str]:
        """Lista todos os templates disponíveis"""
        return list(self.templates.keys())
    
    def validate_template(self, template: str) -> Dict[str, Any]:
        """Valida se um template tem sintaxe correta"""
        try:
            Template(template)
            return {'valid': True, 'errors': []}
        except ValueError as e:
            return {'valid': False, 'errors': [str(e)]}
    
    def get_template_variables(self, template_name: str) -> List[str]:
        """Extrai variáveis de um template"""
        template_str = self.get_template(template_name)
        template = Template(template_str)
        return list(template.pattern.findall(template_str))
