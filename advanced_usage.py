#!/usr/bin/env python3
"""
Exemplo avançado de uso do Prompt Software
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from prompt_software import PromptProcessor, PromptValidator, PromptTemplate, PromptOptimizer
import json


class CustomPromptProcessor(PromptProcessor):
    """Processador personalizado com regras customizadas"""
    
    def __init__(self):
        custom_config = {
            'clean_rules': [
                {'pattern': r'\s+', 'replacement': ' '},
                {'pattern': r'[^\w\s\.\,\!\?\;\:\-\(\)\[\]\{\}\"\']', 'replacement': ''},
                {'pattern': r'\b(q|pq|porq)\b', 'replacement': 'porque'}
            ],
            'enhancement_rules': [
                {'pattern': r'^(?!.*(?:por favor|please|ajude|ajuda))', 'replacement': 'Por favor, '},
                {'pattern': r'^(?!.*(?:explique|descreva|detalhe))', 'replacement': 'explique '}
            ]
        }
        super().__init__(custom_config)


class AdvancedPromptValidator(PromptValidator):
    """Validador avançado com regras personalizadas"""
    
    def __init__(self):
        super().__init__(min_length=15, max_length=800)
    
    def validate(self, prompt: str) -> dict:
        """Validação avançada com mais regras"""
        result = super().validate(prompt)
        
        # Validações adicionais
        if 'codigo' in prompt.lower() and 'python' not in prompt.lower():
            result['warnings'].append("Mencionou código mas não especificou a linguagem")
        
        if any(word in prompt.lower() for word in ['ajuda', 'socorro', 'urgente']):
            result['warnings'].append("Tom de urgência detectado")
        
        # Verifica se há perguntas sem ponto de interrogação
        if any(word in prompt.lower() for word in ['como', 'onde', 'quando', 'porque', 'qual']) and '?' not in prompt:
            result['warnings'].append("Pergunta detectada sem ponto de interrogação")
        
        return result


class CustomPromptTemplate(PromptTemplate):
    """Template personalizado com templates adicionais"""
    
    def load_default_templates(self):
        """Carrega templates padrão + personalizados"""
        super().load_default_templates()
        
        # Adiciona templates personalizados
        custom_templates = {
            'debugging': 'Ajude a debugar o seguinte código {language}: {code} Erro: {error} Sugestão: {suggestion}',
            'refactoring': 'Refatore o seguinte código {language}: {code} Objetivo: {objective} Mantendo: {constraints}',
            'documentation': 'Crie documentação para {code_type}: {content} Formato: {format} Audiência: {audience}',
            'tutorial': 'Crie um tutorial passo a passo sobre {topic} Nível: {level} Duração: {duration} Pré-requisitos: {prerequisites}',
            'api_integration': 'Integre com a API {api_name} para realizar {action} Parâmetros: {parameters} Autenticação: {auth_method}'
        }
        
        self.templates.update(custom_templates)


def batch_process_prompts(prompts: list, processor: PromptProcessor, validator: PromptValidator, optimizer: PromptOptimizer):
    """Processa múltiplos prompts em lote"""
    results = []
    
    for i, prompt in enumerate(prompts, 1):
        print(f"\nProcessando prompt {i}/{len(prompts)}: '{prompt}'")
        
        # Validação
        validation = validator.validate(prompt)
        if not validation['valid']:
            print(f"  Pulando - Prompt inválido: {validation['errors']}")
            continue
        
        # Processamento
        processed = processor.process(prompt)
        
        # Otimização
        optimized = optimizer.optimize(processed.processed_prompt)
        
        result = {
            'original': prompt,
            'processed': processed.processed_prompt,
            'optimized': optimized.optimized_prompt,
            'score': optimized.metadata['optimized_score'],
            'improvements': optimized.improvements,
            'warnings': validation['warnings']
        }
        
        results.append(result)
        print(f"  Score final: {result['score']:.1f}/100")
        print(f"  Melhorias: {len(result['improvements'])}")
    
    return results


def analyze_prompt_quality(prompt: str, optimizer: PromptOptimizer) -> dict:
    """Análise detalhada da qualidade de um prompt"""
    score = optimizer.calculate_prompt_score(prompt)
    
    analysis = {
        'prompt': prompt,
        'overall_score': score,
        'length_analysis': {
            'characters': len(prompt),
            'words': len(prompt.split()),
            'optimal': 50 <= len(prompt) <= 500
        },
        'clarity_indicators': {
            'action_verbs': any(word in prompt.lower() for word in ['explique', 'descreva', 'analise', 'compare', 'crie', 'resolva']),
            'punctuation': any(punct in prompt for punct in ['.', '?', '!']),
            'structure': any(word in prompt.lower() for word in ['passo', 'etapa', 'primeiro', 'segundo'])
        },
        'specificity_indicators': {
            'details_present': len([word for word in ['como', 'porque', 'quando', 'onde', 'quanto', 'qual'] if word in prompt.lower()]),
            'context_words': len([word for word in ['contexto', 'considerando', 'levando', 'sobre'] if word in prompt.lower()])
        }
    }
    
    # Gera recomendações
    recommendations = []
    
    if score < 50:
        recommendations.append("Considiser adicionar mais detalhes e contexto")
    
    if not analysis['clarity_indicators']['action_verbs']:
        recommendations.append("Adicione verbos de ação claros (explique, descreva, etc.)")
    
    if not analysis['clarity_indicators']['punctuation']:
        recommendations.append("Adicione pontuação adequada")
    
    if analysis['length_analysis']['characters'] < 30:
        recommendations.append("O prompt é muito curto, adicione mais contexto")
    
    if analysis['length_analysis']['characters'] > 800:
        recommendations.append("Considere encurtar o prompt para melhor clareza")
    
    analysis['recommendations'] = recommendations
    
    return analysis


def main():
    print("=== Exemplo Avançado do Prompt Software ===\n")
    
    # 1. Componentes personalizados
    print("1. Usando Componentes Personalizados:")
    
    custom_processor = CustomPromptProcessor()
    custom_validator = AdvancedPromptValidator()
    custom_templates = CustomPromptTemplate()
    optimizer = PromptOptimizer()
    
    # Testa processador personalizado
    test_prompt = "me ajuda q eu quero aprender codigo"
    result = custom_processor.process(test_prompt)
    print(f"Original: '{test_prompt}'")
    print(f"Personalizado: '{result.processed_prompt}'")
    print(f"Regras aplicadas: {result.metadata}")
    print("-" * 50)
    
    # 2. Templates personalizados
    print("\n2. Templates Personalizados:")
    
    custom_examples = [
        ('debugging', {
            'language': 'Python',
            'code': 'def fibonacci(n): return fibonacci(n-1) + fibonacci(n-2)',
            'error': 'RecursionError',
            'suggestion': 'Adicionar caso base'
        }),
        ('tutorial', {
            'topic': 'Machine Learning',
            'level': 'iniciante',
            'duration': '2 horas',
            'prerequisites': 'Python básico, estatística'
        })
    ]
    
    for template_name, params in custom_examples:
        rendered = custom_templates.render(template_name, **params)
        print(f"\nTemplate '{template_name}':")
        print(f"  {rendered}")
    
    # 3. Processamento em lote
    print("\n\n3. Processamento em Lote:")
    
    batch_prompts = [
        "me ajuda com python",
        "explique IA",
        "crie texto sobre tecnologia",
        "compare react com vue",
        "debugue meu código javascript"
    ]
    
    batch_results = batch_process_prompts(
        batch_prompts, 
        custom_processor, 
        custom_validator, 
        optimizer
    )
    
    # 4. Análise detalhada de qualidade
    print("\n\n4. Análise Detalhada de Qualidade:")
    
    analysis_prompts = [
        "ajuda",
        "Por favor, explique detalhadamente como funciona a fotossíntese nas plantas, incluindo as etapas do processo e as condições necessárias",
        "crie uma coisa",
        "compare Python com JavaScript considerando performance, sintaxe, ecossistema e casos de uso"
    ]
    
    for prompt in analysis_prompts:
        analysis = analyze_prompt_quality(prompt, optimizer)
        
        print(f"\nAnálise do prompt: '{prompt}'")
        print(f"Score geral: {analysis['overall_score']:.1f}/100")
        print(f"Comprimento: {analysis['length_analysis']['characters']} chars, {analysis['length_analysis']['words']} palavras")
        print(f"Otimalidade: {'Sim' if analysis['length_analysis']['optimal'] else 'Não'}")
        
        if analysis['recommendations']:
            print("Recomendações:")
            for rec in analysis['recommendations']:
                print(f"  - {rec}")
        print("-" * 60)
    
    # 5. Exportação de resultados
    print("\n\n5. Exportação de Resultados:")
    
    # Prepara dados para exportação
    export_data = {
        'batch_results': batch_results,
        'analysis_summary': {
            'total_prompts': len(batch_prompts),
            'average_score': sum(r['score'] for r in batch_results) / len(batch_results) if batch_results else 0,
            'total_improvements': sum(len(r['improvements']) for r in batch_results)
        },
        'template_count': len(custom_templates.list_templates()),
        'optimization_rules': len(optimizer.optimization_rules)
    }
    
    # Exporta para JSON
    with open('/home/Diogo/Documentos/dados2/examples/results.json', 'w', encoding='utf-8') as f:
        json.dump(export_data, f, ensure_ascii=False, indent=2)
    
    print("Resultados exportados para 'examples/results.json'")
    print(f"Resumo:")
    print(f"  Prompts processados: {export_data['analysis_summary']['total_prompts']}")
    print(f"  Score médio: {export_data['analysis_summary']['average_score']:.1f}")
    print(f"  Total de melhorias: {export_data['analysis_summary']['total_improvements']}")
    print(f"  Templates disponíveis: {export_data['template_count']}")


if __name__ == "__main__":
    main()
