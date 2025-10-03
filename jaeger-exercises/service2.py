from flask import Flask, jsonify
from utils import setup_tracing, instrument_flask_app, get_tracer
import time
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configurar tracing
setup_tracing("service2")
instrument_flask_app(app)
tracer = get_tracer(__name__)

@app.route("/process")
def process():
    with tracer.start_as_current_span("service2-process") as span:
        span.set_attribute("operation.type", "processing")
        span.set_attribute("processing.complexity", "high")
        span.set_attribute("expected.duration", 0.3)
        
        logger.info("Service2: Iniciando processamento complexo...")
        
        # Simular várias etapas de processamento
        with tracer.start_as_current_span("data-validation") as validation_span:
            validation_span.set_attribute("step", "validation")
            time.sleep(0.1)
            logger.info("Service2: Validação de dados concluída")
        
        with tracer.start_as_current_span("business-logic") as logic_span:
            logic_span.set_attribute("step", "business_logic")
            time.sleep(0.15)
            logger.info("Service2: Lógica de negócio processada")
        
        with tracer.start_as_current_span("data-persistence") as persist_span:
            persist_span.set_attribute("step", "persistence")
            time.sleep(0.05)
            logger.info("Service2: Dados persistidos")
        
        result = {
            "message": "Processed by Service 2",
            "service": "service2",
            "processing_steps": ["validation", "business_logic", "persistence"],
            "total_duration": "~300ms",
            "status": "success"
        }
        
        span.set_attribute("result.status", "success")
        span.set_attribute("steps.completed", 3)
        logger.info("Service2: Processamento complexo concluído")
        
        return jsonify(result)

@app.route("/health")
def health():
    """Endpoint de health check"""
    return jsonify({"status": "healthy", "service": "service2"})

@app.route("/")
def index():
    """Endpoint raiz com informações do serviço"""
    return jsonify({
        "service": "service2",
        "version": "1.0.0",
        "endpoints": ["/process", "/health"]
    })

if __name__ == "__main__":
    app.run(port=5001)