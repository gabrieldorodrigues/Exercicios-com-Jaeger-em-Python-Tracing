from flask import Flask, jsonify, request
from utils import setup_tracing, instrument_flask_app, get_tracer
import time
import random
import logging
import uuid

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configurar tracing
setup_tracing("advanced-service")
instrument_flask_app(app)
tracer = get_tracer(__name__)

@app.route("/advanced", methods=["GET", "POST"])
def advanced():
    # Gerar ID único para a operação
    operation_id = str(uuid.uuid4())[:8]
    
    with tracer.start_as_current_span("advanced-operation") as span:
        # Atributos básicos
        span.set_attribute("user.id", "123")
        span.set_attribute("env", "dev")
        span.set_attribute("operation.id", operation_id)
        span.set_attribute("http.method", request.method)
        
        # Atributos dinâmicos
        user_agent = request.headers.get('User-Agent', 'unknown')
        span.set_attribute("http.user_agent", user_agent)
        
        # Simular diferentes tipos de processamento
        processing_type = random.choice(["fast", "medium", "slow"])
        span.set_attribute("processing.type", processing_type)
        
        try:
            logger.info(f"Iniciando operação avançada {operation_id} - Tipo: {processing_type}")
            
            # Simular processamento baseado no tipo
            if processing_type == "fast":
                time.sleep(0.05)
                error_chance = 0.1  # 10% chance de erro
            elif processing_type == "medium":
                time.sleep(0.1)
                error_chance = 0.3  # 30% chance de erro
            else:  # slow
                time.sleep(0.2)
                error_chance = 0.5  # 50% chance de erro
            
            span.set_attribute("processing.duration", time.time())
            
            # Simular erro baseado na chance
            if random.random() < error_chance:
                error_types = ["ValidationError", "ProcessingError", "TimeoutError"]
                error_type = random.choice(error_types)
                raise Exception(f"Simulated {error_type}: Operação {operation_id} falhou")
            
            # Sucesso
            span.set_status("OK")
            span.set_attribute("result.status", "success")
            span.set_attribute("error.occurred", False)
            
            result = {
                "message": "Success",
                "operation_id": operation_id,
                "processing_type": processing_type,
                "service": "advanced-service",
                "timestamp": time.time(),
                "status": "success"
            }
            
            logger.info(f"Operação {operation_id} concluída com sucesso")
            
        except Exception as e:
            # Erro
            span.set_status("ERROR", str(e))
            span.set_attribute("result.status", "error")
            span.set_attribute("error.occurred", True)
            span.set_attribute("error.type", type(e).__name__)
            span.set_attribute("error.message", str(e))
            
            logger.error(f"Operação {operation_id} falhou: {e}")
            
            result = {
                "message": "Error",
                "operation_id": operation_id,
                "processing_type": processing_type,
                "error": str(e),
                "service": "advanced-service",
                "timestamp": time.time(),
                "status": "error"
            }
        
        return jsonify(result)

@app.route("/metrics")
def metrics():
    """Endpoint para métricas simples"""
    with tracer.start_as_current_span("metrics-collection") as span:
        span.set_attribute("operation.type", "metrics")
        
        # Simular coleta de métricas
        time.sleep(0.01)
        
        metrics_data = {
            "cpu_usage": random.uniform(10, 80),
            "memory_usage": random.uniform(30, 90),
            "requests_per_minute": random.randint(50, 200),
            "error_rate": random.uniform(0, 5),
            "service": "advanced-service"
        }
        
        span.set_attribute("metrics.collected", True)
        return jsonify(metrics_data)

@app.route("/health")
def health():
    """Endpoint de health check"""
    return jsonify({"status": "healthy", "service": "advanced-service"})

@app.route("/")
def index():
    """Endpoint raiz com informações do serviço"""
    return jsonify({
        "service": "advanced-service",
        "version": "1.0.0",
        "endpoints": ["/advanced", "/metrics", "/health"]
    })

if __name__ == "__main__":
    app.run(port=5000)