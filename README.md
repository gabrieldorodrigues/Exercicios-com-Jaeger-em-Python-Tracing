# Exercícios com Jaeger em Python: Tracing Distribuído

Este repositório contém exercícios práticos sobre observabilidade e tracing distribuído usando Jaeger com OpenTelemetry em Python.

## Pré-requisitos

- Python 3.9 ou superior
- Docker (opcional, para Jaeger completo)

## Setup Rápido

```bash
# 1. Configurar ambiente
python setup_simple.py

# 2. Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Executar exercícios
cd jaeger-exercises
python basic_service.py
```

## Exercícios

### Exercício 1: Serviço Básico

```bash
python basic_service.py
```

### Exercício 2: Serviços Distribuídos

```bash
# Terminal 1
python service1.py

# Terminal 2
python service2.py
```

### Exercício 3: Recursos Avançados

```bash
python advanced_service.py
```

## Testes

```bash
# Teste simples
python simple_test.py "http://localhost:5000/health"

# Teste completo
python test_runner.py
```

## Estrutura do Projeto

```
jaeger-exercises/
├── basic_service.py      # Exercício 1: Serviço básico
├── service1.py          # Exercício 2: Serviço orquestrador
├── service2.py          # Exercício 2: Serviço processador
├── advanced_service.py  # Exercício 3: Recursos avançados
├── utils.py             # Utilitários OpenTelemetry
├── simple_test.py       # Testes simples
├── test_runner.py       # Testes automatizados
└── requirements.txt     # Dependências Python
```

## Solução de Problemas

### Docker não disponível

O projeto funciona sem Docker. Os traces serão exibidos no console.

### Porta ocupada

```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :5000
kill -9 <PID>
```

### Reinstalar dependências

```bash
pip install --force-reinstall -r requirements.txt
```

## Jaeger (Opcional)

Se tiver Docker instalado:

```bash
docker run -d --name jaeger \
  -p 16686:16686 \
  -p 4317:4317 \
  jaegertracing/all-in-one:latest
```

Acesse: http://localhost:16686

## Contribuição

1. Fork o repositório
2. Crie uma branch para sua feature
3. Faça commit das suas mudanças
4. Abra um Pull Request

## Licença

MIT License
