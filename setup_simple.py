"""
Setup script alternativo para configurar o ambie        subprocess.run(cmd, check=True)
        print("Jaeger iniciado com sucesso - Acesse http://localhost:16686")
        return True
    except subprocess.CalledProcessError:
        print("Aviso: Container já existe ou erro ao iniciar. Removendo e tentando novamente...")
        subprocess.run(["docker", "stop", "jaeger"], capture_output=True)
        subprocess.run(["docker", "rm", "jaeger"], capture_output=True)
        try:
            subprocess.run(cmd, check=True)
            print("Jaeger iniciado com sucesso - Acesse http://localhost:16686")
            return True
        except subprocess.CalledProcessError:
            print("Erro: Não foi possível iniciar Jaeger com Docker")
            return Falsecios Jaeger
sem dependência obrigatória do Docker
"""
import subprocess
import sys
import os

def create_venv():
    """Cria ambiente virtual"""
    print("Criando ambiente virtual...")
    subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
    print("Ambiente virtual criado com sucesso")

def install_dependencies():
    """Instala dependências"""
    print("Instalando dependências...")
    if os.name == 'nt':  # Windows
        pip_path = os.path.join("venv", "Scripts", "pip.exe")
    else:  # Linux/Mac
        pip_path = os.path.join("venv", "bin", "pip")
    
    subprocess.run([pip_path, "install", "-r", "jaeger-exercises/requirements.txt"], check=True)
    print("Dependências instaladas com sucesso")

def check_docker():
    """Verifica se Docker está disponível"""
    try:
        subprocess.run(["docker", "--version"], check=True, capture_output=True)
        print("Docker disponível")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Aviso: Docker não encontrado ou não está rodando")
        return False

def start_jaeger_with_docker():
    """Inicia container Jaeger"""
    print("Iniciando Jaeger com Docker...")
    cmd = [
        "docker", "run", "-d", "--name", "jaeger",
        "-e", "COLLECTOR_ZIPKIN_HOST_PORT=:9411",
        "-p", "5775:5775/udp",
        "-p", "6831:6831/udp", 
        "-p", "6832:6832/udp",
        "-p", "5778:5778",
        "-p", "16686:16686",
        "-p", "9411:9411",
        "-p", "4317:4317",
        "-p", "4318:4318",
        "jaegertracing/all-in-one:latest"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("✅ Jaeger iniciado - Acesse http://localhost:16686")
        return True
    except subprocess.CalledProcessError:
        print("Aviso: Container já existe ou erro ao iniciar. Removendo e tentando novamente...")
        subprocess.run(["docker", "stop", "jaeger"], capture_output=True)
        subprocess.run(["docker", "rm", "jaeger"], capture_output=True)
        try:
            subprocess.run(cmd, check=True)
            print("✅ Jaeger iniciado - Acesse http://localhost:16686")
            return True
        except subprocess.CalledProcessError:
            print("❌ Erro ao iniciar Jaeger com Docker")
            return False

def setup_mock_jaeger():
    """Configura um mock/simulador do Jaeger para desenvolvimento sem Docker"""
    print("Configurando modo desenvolvimento sem Docker...")
    
    # Criar arquivo de configuração para desenvolvimento
    mock_config = """
# Configuração para desenvolvimento sem Jaeger
# Os traces serão exibidos no console em vez de enviados para o Jaeger

DEVELOPMENT_MODE=true
CONSOLE_EXPORTER=true
JAEGER_ENDPOINT=mock://localhost:4317
"""
    
    with open("jaeger-exercises/.env", "w") as f:
        f.write(mock_config)
    
    print("Modo desenvolvimento configurado com sucesso")
    print("Observação: Os traces serão exibidos no console em vez do Jaeger UI")
    print("Dica: Para usar o Jaeger completo, instale e inicie o Docker Desktop")

if __name__ == "__main__":
    print("🚀 Configurando ambiente para exercícios Jaeger...")
    
    # Setup básico sempre necessário
    create_venv()
    install_dependencies()
    
    # Tentar configurar Jaeger
    if check_docker():
        if start_jaeger_with_docker():
            print("\n🎉 Setup completo com Jaeger!")
            print("📊 Jaeger UI: http://localhost:16686")
        else:
            print("\n⚠️ Docker disponível mas erro ao iniciar Jaeger")
            setup_mock_jaeger()
    else:
        print("\n📋 Docker não disponível - configurando modo desenvolvimento")
        setup_mock_jaeger()
    
    print("\n🎯 Próximos passos:")
    print("1. Ative o ambiente virtual:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Execute os exercícios:")
    print("   cd jaeger-exercises")
    print("   python basic_service.py")
    print("3. Teste os endpoints:")
    print("   curl http://localhost:5000/process")
    
    if not check_docker():
        print("\n💡 Para instalar Docker:")
        print("   - Windows: Docker Desktop para Windows")
        print("   - Linux: sudo apt install docker.io")
        print("   - Mac: Docker Desktop para Mac")