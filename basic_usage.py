#!/usr/bin/env python3
"""
Exemplo básico de uso do Prompt Software
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from prompt_software import PromptProcessor, PromptValidator, PromptTemplate, PromptOptimizer


def main():
    print("=== Exemplo Básico do Prompt Software ===\n")
    
    # 1. Processamento de Prompts
    print("1. Processamento de Prompts:")
    processor = PromptProcessor()
    
    prompts = [
        "  me   ajuda   com   python  ",
        "explique machine learning",
        "crie um texto sobre IA"
    ]
    
    for prompt in prompts:
        result = processor.process(prompt)
        print(f"Original: '{result.original_prompt}'")
        print(f"Processado: '{result.processed_prompt}'")
        print(f"Metadata: {result.metadata}")
        print("-" * 50)
    
    # 2. Validação de Prompts
    print("\n2. Validação de Prompts:")
    validator = PromptValidator(min_length=10, max_length=200)
    
    test_prompts = [
        "Oi",  # Muito curto
        "Por favor, explique como funciona a fotossíntese",  # Bom
        "O a de do em para o a",  # Genérico
        "12345 !@#$%"  # Sem letras
    ]
    
    for prompt in test_prompts:
        validation = validator.validate(prompt)
        print(f"Prompt: '{prompt}'")
        print(f"Válido: {validation['valid']}")
        if validation['errors']:
            print(f"Erros: {validation['errors']}")
        if validation['warnings']:
            print(f"Avisos: {validation['warnings']}")
        print("-" * 30)
    
    # 3. Uso de Templates
    print("\n3. Uso de Templates:")
    templates = PromptTemplate()
    
    # Listar templates disponíveis
    print("Templates disponíveis:")
    for template_name in templates.list_templates():
        print(f"  - {template_name}")
    
    print("\nExemplos de renderização:")
    
    examples = [
        ('question', {'question': 'Como funciona a fotossíntese?'}),
        ('task', {'task': 'analisar dados', 'parameters': 'usando pandas e numpy'}),
        ('code', {'language': 'Python', 'description': 'função fibonacci recursiva'}),
        ('comparison', {'item1': 'Python', 'item2': 'JavaScript', 'aspects': 'performance, sintaxe, ecossistema'})
    ]
    
    for template_name, params in examples:
        rendered = templates.render(template_name, **params)
        print(f"\nTemplate '{template_name}':")
        print(f"  {rendered}")
    
    # 4. Otimização de Prompts
    print("\n\n4. Otimização de Prompts:")
    optimizer = PromptOptimizer()
    
    prompts_to_optimize = [
        "me ajuda com código",
        "explique isso",
        "crie uma coisa sobre tecnologia",
        "compare python com js"
    ]
    
    for prompt in prompts_to_optimize:
        result = optimizer.optimize(prompt)
        
        print(f"\nPrompt original: '{result.original_prompt}'")
        print(f"Prompt otimizado: '{result.optimized_prompt}'")
        print(f"Score original: {result.metadata['original_score']:.1f}")
        print(f"Score otimizado: {result.metadata['optimized_score']:.1f}")
        print(f"Melhoria: +{result.score_improvement:.1f}")
        
        if result.improvements:
            print("Melhorias aplicadas:")
            for improvement in result.improvements:
                print(f"  - {improvement}")
        print("-" * 60)
    
    # 5. Exemplo completo de workflow
    print("\n\n5. Workflow Completo:")
    print("Processando um prompt do início ao fim...")
    
    user_input = "me ajuda com uma coisa"
    print(f"Input do usuário: '{user_input}'")
    
    # Validação
    validation = validator.validate(user_input)
    if not validation['valid']:
        print(f"Prompt inválido: {validation['errors']}")
        return
    
    # Processamento
    processed = processor.process(user_input)
    print(f"Processado: '{processed.processed_prompt}'")
    
    # Otimização
    optimized = optimizer.optimize(processed.processed_prompt)
    print(f"Otimizado: '{optimized.optimized_prompt}'")
    
    # Resultado final
    print(f"\nResultado final:")
    print(f"  Prompt original: '{user_input}'")
    print(f"  Prompt final: '{optimized.optimized_prompt}'")
    print(f"  Score final: {optimized.metadata['optimized_score']:.1f}/100")
    print(f"  Total de melhorias: {len(optimized.improvements)}")


if __name__ == "__main__":
    main()
