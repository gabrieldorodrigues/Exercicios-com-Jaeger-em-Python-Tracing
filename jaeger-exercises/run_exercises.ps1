# Script melhorado para execução dos exercícios Jaeger
param(
    [Parameter(Position=0)]
    [ValidateSet("setup", "ex1", "ex2", "ex3", "ex4", "test", "stop", "help")]
    [string]$Action = "help"
)

function Show-Help {
    Write-Host "🚀 Exercícios Jaeger - Script de Execução" -ForegroundColor Cyan
    Write-Host "=========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Uso: .\run_exercises.ps1 [ação]" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Ações disponíveis:" -ForegroundColor Green
    Write-Host "  setup    - Configura ambiente e inicia Jaeger"
    Write-Host "  ex1      - Executa Exercício 1 (Serviço Básico)"
    Write-Host "  ex2      - Executa Exercício 2 (Serviços Distribuídos)"
    Write-Host "  ex3      - Executa Exercício 3 (Serviço Avançado)"
    Write-Host "  ex4      - Executa Exercício 4 (Análise de Performance)"
    Write-Host "  test     - Executa testes automatizados"
    Write-Host "  stop     - Para todos os serviços e Jaeger"
    Write-Host "  help     - Mostra esta ajuda"
    Write-Host ""
    Write-Host "Exemplos:" -ForegroundColor Yellow
    Write-Host "  .\run_exercises.ps1 setup"
    Write-Host "  .\run_exercises.ps1 ex1"
    Write-Host "  .\run_exercises.ps1 test"
}

function Setup-Environment {
    Write-Host "🔧 Configurando ambiente..." -ForegroundColor Cyan
    
    # Verificar se Python está instalado
    try {
        $pythonVersion = python --version 2>$null
        Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
    } catch {
        Write-Host "❌ Python não encontrado. Instale Python 3.9 ou superior." -ForegroundColor Red
        return $false
    }
    
    # Verificar se Docker está instalado
    try {
        $dockerVersion = docker --version 2>$null
        Write-Host "✅ Docker encontrado: $dockerVersion" -ForegroundColor Green
    } catch {
        Write-Host "❌ Docker não encontrado. Instale Docker Desktop." -ForegroundColor Red
        return $false
    }
    
    # Criar ambiente virtual se não existir
    if (!(Test-Path "venv")) {
        Write-Host "📦 Criando ambiente virtual..." -ForegroundColor Yellow
        python -m venv venv
    }
    
    # Ativar ambiente virtual
    Write-Host "🔄 Ativando ambiente virtual..." -ForegroundColor Yellow
    & "venv\Scripts\Activate.ps1"
    
    # Instalar dependências
    Write-Host "📥 Instalando dependências..." -ForegroundColor Yellow
    pip install -r requirements.txt
    
    # Parar container Jaeger existente
    docker stop jaeger 2>$null
    docker rm jaeger 2>$null
    
    # Iniciar Jaeger
    Write-Host "🚀 Iniciando Jaeger..." -ForegroundColor Yellow
    docker run -d --name jaeger `
        -e COLLECTOR_ZIPKIN_HOST_PORT=:9411 `
        -p 5775:5775/udp `
        -p 6831:6831/udp `
        -p 6832:6832/udp `
        -p 5778:5778 `
        -p 16686:16686 `
        -p 9411:9411 `
        -p 4317:4317 `
        -p 4318:4318 `
        jaegertracing/all-in-one:latest
    
    # Aguardar Jaeger inicializar
    Write-Host "⏳ Aguardando Jaeger inicializar..." -ForegroundColor Yellow
    Start-Sleep -Seconds 5
    
    Write-Host "✅ Setup concluído!" -ForegroundColor Green
    Write-Host "🌐 Jaeger disponível em: http://localhost:16686" -ForegroundColor Cyan
    return $true
}

function Run-Exercise1 {
    Write-Host "🧪 Executando Exercício 1 - Serviço Básico" -ForegroundColor Cyan
    & "venv\Scripts\Activate.ps1"
    Start-Process -FilePath "python" -ArgumentList "basic_service.py" -WindowStyle Normal
    Write-Host "✅ Serviço básico iniciado na porta 5000" -ForegroundColor Green
    Write-Host "🔗 Teste: http://localhost:5000/process" -ForegroundColor Yellow
}

function Run-Exercise2 {
    Write-Host "🧪 Executando Exercício 2 - Serviços Distribuídos" -ForegroundColor Cyan
    & "venv\Scripts\Activate.ps1"
    
    # Iniciar Service1
    Start-Process -FilePath "python" -ArgumentList "service1.py" -WindowStyle Normal
    Write-Host "✅ Service1 iniciado na porta 5000" -ForegroundColor Green
    
    # Aguardar um pouco antes de iniciar Service2
    Start-Sleep -Seconds 2
    
    # Iniciar Service2
    Start-Process -FilePath "python" -ArgumentList "service2.py" -WindowStyle Normal
    Write-Host "✅ Service2 iniciado na porta 5001" -ForegroundColor Green
    Write-Host "🔗 Teste: http://localhost:5000/start" -ForegroundColor Yellow
}

function Run-Exercise3 {
    Write-Host "🧪 Executando Exercício 3 - Serviço Avançado" -ForegroundColor Cyan
    & "venv\Scripts\Activate.ps1"
    Start-Process -FilePath "python" -ArgumentList "advanced_service.py" -WindowStyle Normal
    Write-Host "✅ Serviço avançado iniciado na porta 5000" -ForegroundColor Green
    Write-Host "🔗 Teste: http://localhost:5000/advanced" -ForegroundColor Yellow
}

function Run-Exercise4 {
    Write-Host "🧪 Executando Exercício 4 - Análise de Performance" -ForegroundColor Cyan
    Write-Host "📝 Use os serviços do Exercício 2 para análise de performance" -ForegroundColor Yellow
    Run-Exercise2
}

function Run-Tests {
    Write-Host "🧪 Executando testes automatizados..." -ForegroundColor Cyan
    & "venv\Scripts\Activate.ps1"
    python test_runner.py
}

function Stop-Services {
    Write-Host "🛑 Parando serviços..." -ForegroundColor Yellow
    
    # Parar processos Python
    Get-Process | Where-Object {$_.ProcessName -eq "python" -and $_.MainWindowTitle -like "*flask*"} | Stop-Process -Force 2>$null
    
    # Parar container Jaeger
    docker stop jaeger 2>$null
    docker rm jaeger 2>$null
    
    Write-Host "✅ Todos os serviços foram parados" -ForegroundColor Green
}

# Executar ação baseada no parâmetro
switch ($Action) {
    "setup" { Setup-Environment }
    "ex1" { Run-Exercise1 }
    "ex2" { Run-Exercise2 }
    "ex3" { Run-Exercise3 }
    "ex4" { Run-Exercise4 }
    "test" { Run-Tests }
    "stop" { Stop-Services }
    "help" { Show-Help }
    default { Show-Help }
}

# Exercício 4
# Usar service1.py e service2.py
# Gerar carga:
1..10 | ForEach-Object { curl http://localhost:5000/start }
# Otimizar service2.py alterando time.sleep(0.3) para time.sleep(0.1)

# Parar Jaeger
docker stop jaeger
docker rm jaeger