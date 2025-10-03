"""
Script de teste automatizado para os exercícios Jaeger
"""
import requests
import time
import json
import sys
from concurrent.futures import ThreadPoolExecutor
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class JaegerTestRunner:
    def __init__(self):
        self.base_urls = {
            'basic': 'http://localhost:5000',
            'service1': 'http://localhost:5000', 
            'service2': 'http://localhost:5001',
            'advanced': 'http://localhost:5000'
        }
    
    def test_service_health(self, service_name, url):
        """Testa se o serviço está rodando"""
        try:
            response = requests.get(f"{url}/health", timeout=5)
            if response.status_code == 200:
                logger.info(f"SUCESSO: {service_name} está rodando")
                return True
            else:
                logger.error(f"ERRO: {service_name} retornou status {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            logger.error(f"ERRO: {service_name} não está acessível: {e}")
            return False
    
    def run_basic_service_tests(self):
        """Exercício 1: Testa serviço básico"""
        logger.info("TESTE: Exercício 1 - Serviço Básico")
        
        if not self.test_service_health("Basic Service", self.base_urls['basic']):
            return False
        
        try:
            # Teste endpoint principal
            response = requests.get(f"{self.base_urls['basic']}/process")
            data = response.json()
            logger.info(f"RESPOSTA: {data['message']}")
            
            # Múltiplas requisições para gerar traces
            logger.info("Gerando múltiplos traces...")
            for i in range(5):
                requests.get(f"{self.base_urls['basic']}/process")
                time.sleep(0.5)
            
            logger.info("CONCLUÍDO: Exercício 1 - Verifique traces no Jaeger")
            return True
            
        except Exception as e:
            logger.error(f"ERRO: Falha no teste básico: {e}")
            return False

if __name__ == "__main__":
    runner = JaegerTestRunner()
    
    if len(sys.argv) > 1:
        test_name = sys.argv[1].lower()
        if test_name == "basic":
            runner.run_basic_service_tests()
        else:
            print("Uso: python test_runner.py [basic|distributed|advanced|performance]")
    else:
        print("Executando teste básico...")
        runner.run_basic_service_tests()