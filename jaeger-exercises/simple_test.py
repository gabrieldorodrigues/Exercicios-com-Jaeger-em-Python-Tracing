"""
Script simples para testar os serviços localmente
"""
import requests
import json
import time
import sys

def test_service(url, service_name):
    """Testa um serviço"""
    try:
        print(f"TESTE: Testando {service_name} em {url}")
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"SUCESSO: {service_name} respondeu:")
                print(f"   Status: {response.status_code}")
                print(f"   Resposta: {json.dumps(data, indent=2)}")
            except:
                print(f"SUCESSO: {service_name} respondeu:")
                print(f"   Status: {response.status_code}")
                print(f"   Resposta: {response.text}")
        else:
            print(f"AVISO: {service_name} respondeu com status {response.status_code}")
            
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"ERRO: {service_name} não está rodando ou não está acessível")
        return False
    except requests.exceptions.Timeout:
        print(f"TIMEOUT: {service_name} demorou para responder")
        return False
    except Exception as e:
        print(f"ERRO: Erro ao testar {service_name}: {e}")
        return False

def test_all_endpoints():
    """Testa todos os endpoints dos exercícios"""
    print("INICIANDO: Testes dos exercícios Jaeger...\n")
    
    tests = [
        ("http://localhost:5000/", "Serviço Básico - Info"),
        ("http://localhost:5000/health", "Serviço Básico - Health"),
        ("http://localhost:5000/process", "Serviço Básico - Process"),
        ("http://localhost:5000/advanced", "Serviço Avançado - Advanced"),
        ("http://localhost:5000/metrics", "Serviço Avançado - Metrics"),
        ("http://localhost:5000/start", "Service1 - Start (chamará Service2)"),
        ("http://localhost:5001/", "Service2 - Info"),
        ("http://localhost:5001/health", "Service2 - Health"),
        ("http://localhost:5001/process", "Service2 - Process"),
    ]
    
    results = []
    for url, name in tests:
        result = test_service(url, name)
        results.append((name, result))
        print()  # linha em branco
        time.sleep(0.5)  # pequena pausa entre testes
    
    # Resumo
    print("="*60)
    print("RESUMO DOS TESTES")
    print("="*60)
    
    for name, success in results:
        status = "SUCESSO" if success else "FALHOU"
        print(f"{status} - {name}")
    
    successful = sum(1 for _, success in results if success)
    print(f"\nTotal: {successful}/{len(results)} testes passaram")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
        service_name = sys.argv[2] if len(sys.argv) > 2 else "Serviço"
        test_service(url, service_name)
    else:
        test_all_endpoints()