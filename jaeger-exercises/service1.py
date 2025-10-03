from flask import Flask, jsonify
from utils import setup_tracing, instrument_flask_app, instrument_requests, get_tracer
import requests
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configurar tracing
setup_tracing("service1")
instrument_flask_app(app)
instrument_requests()
tracer = get_tracer(__name__)

@app.route("/start")
def start():
    with tracer.start_as_current_span("service1-start") as span:
        span.set_attribute("operation.type", "orchestration")
        span.set_attribute("target.service", "service2")
        
        try:
            logger.info("Service1: Iniciando chamada para Service2...")
            response = requests.get("http://localhost:5001/process", timeout=10)
            response.raise_for_status()
            
            span.set_attribute("http.status_code", response.status_code)
            span.set_attribute("operation.success", True)
            
            result = {
                "message": "Service 1 -> Service 2 communication successful",
                "service1_status": "success",
                "service2_response": response.json(),
                "total_services": 2
            }
            
            logger.info("Service1: Comunicação com Service2 bem-sucedida")
            return jsonify(result)
            
        except requests.exceptions.RequestException as e:
            span.set_attribute("operation.success", False)
            span.set_attribute("error.message", str(e))
            span.set_status("ERROR", str(e))
            
            logger.error(f"Service1: Erro na comunicação com Service2: {e}")
            return jsonify({
                "error": "Failed to communicate with Service2",
                "details": str(e)
            }), 500

@app.route("/health")
def health():
    """Endpoint de health check"""
    return jsonify({"status": "healthy", "service": "service1"})

@app.route("/")
def index():
    """Endpoint raiz com informações do serviço"""
    return jsonify({
        "service": "service1",
        "version": "1.0.0",
        "endpoints": ["/start", "/health"]
    })

if __name__ == "__main__":
    app.run(port=5000)