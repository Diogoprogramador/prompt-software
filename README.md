# Prompt Software

Uma biblioteca Python poderosa para processamento, validação e otimização de prompts projetada para melhorar a interação com modelos de linguagem e outras aplicações de IA.

## Características

- **Processamento de Prompts**: Limpeza, normalização e enhancement de prompts
- **Validação Inteligente**: Verificação automática de qualidade e completude
- **Templates Pré-definidos**: Coleção de templates para casos de uso comuns
- **Otimização Automática**: Melhoria de prompts usando técnicas avançadas
- **Sistema de Pontuação**: Avaliação quantitativa da qualidade de prompts
- **Extensível**: Fácil adição de novas regras e templates

## Instalação

```bash
pip install -r requirements.txt
```

## Guia Rápido

### Processamento Básico

```python
from src.prompt_software import PromptProcessor

# Criar processador
processor = PromptProcessor()

# Processar um prompt
result = processor.process("me ajuda com código python")
print(result.processed_prompt)
# Saída: "Por favor, me ajuda com código python"
```

### Validação de Prompts

```python
from src.prompt_software import PromptValidator

validator = PromptValidator(min_length=10, max_length=500)
validation = validator.validate("Explique machine learning")

if validation['valid']:
    print("Prompt válido!")
else:
    print("Erros:", validation['errors'])
```

### Templates

```python
from src.prompt_software import PromptTemplate

templates = PromptTemplate()

# Usar template pré-definido
prompt = templates.render(
    'question',
    question="Como funciona a fotossíntese?"
)
print(prompt)
# Saída: "Por favor, responda à seguinte pergunta: Como funciona a fotossíntese?"
```

### Otimização

```python
from src.prompt_software import PromptOptimizer

optimizer = PromptOptimizer()
result = optimizer.optimize("me ajuda com código")

print("Original:", result.original_prompt)
print("Otimizado:", result.optimized_prompt)
print("Melhorias:", result.improvements)
print("Melhoria na pontuação:", result.score_improvement)
```

## Estrutura do Projeto

```
prompt-software/
    src/
        prompt_software/
            __init__.py          # Interface principal
            core.py              # Processador e Validador
            templates.py         # Sistema de templates
            optimizers.py        # Otimizador de prompts
    tests/                     # Testes automatizados
    examples/                  # Exemplos de uso
    docs/                      # Documentação detalhada
    requirements.txt           # Dependências
    README.md                  # Este arquivo
```

## Templates Disponíveis

- `question` - Para fazer perguntas
- `task` - Para solicitar tarefas específicas
- `explanation` - Para pedir explicações detalhadas
- `comparison` - Para comparações
- `creative` - Para solicitações criativas
- `analysis` - Para análises
- `troubleshooting` - Para resolução de problemas
- `learning` - Para aprendizado
- `code` - Para geração de código
- `review` - Para revisão de conteúdo

## Estratégias de Otimização

- **Clareza**: Remove ambiguidades e adiciona verbos de ação
- **Especificidade**: Substitui termos genéricos por específicos
- **Contexto**: Adiciona contexto quando ausente
- **Estrutura**: Melhora a organização lógica

## Configuração Avançada

### Configuração do Processador

```python
config = {
    'clean_rules': [
        {'pattern': r'\s+', 'replacement': ' '},
        {'pattern': r'[^\w\s\.\,\!\?]', 'replacement': ''}
    ],
    'enhancement_rules': [
        {'pattern': r'^(?!.*(?:por favor))', 'replacement': 'Por favor, '}
    ]
}

processor = PromptProcessor(config)
```

### Validação Personalizada

```python
validator = PromptValidator(
    min_length=20,
    max_length=1000
)
```

## Exemplos de Uso

### Exemplo 1: Processamento em Lote

```python
from src.prompt_software import PromptProcessor

prompts = [
    "me ajuda com python",
    "explique IA",
    "crie um texto sobre tecnologia"
]

processor = PromptProcessor()
results = [processor.process(p) for p in prompts]

for result in results:
    print(f"Original: {result.original_prompt}")
    print(f"Processado: {result.processed_prompt}")
    print("-" * 50)
```

### Exemplo 2: Template Personalizado

```python
from src.prompt_software import PromptTemplate

templates = PromptTemplate()
templates.add_template(
    'custom_task',
    'Execute {task} usando {tool} com {complexity} complexidade'
)

prompt = templates.render(
    'custom_task',
    task="análise de dados",
    tool="pandas",
    complexity="baixa"
)
```

## Contribuição

Contribuições são bem-vindas! Por favor:

1. Fork este repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo LICENSE para detalhes.

## Autor

Seu Nome - seu.email@example.com

## Changelog

### v1.0.0
- Release inicial
- Processamento básico de prompts
- Sistema de templates
- Otimização automática
- Validação de prompts
