from flask import Flask, jsonify
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.instrumentation.flask import FlaskInstrumentor
import time
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configurar tracing
resource = Resource(attributes={
    SERVICE_NAME: "basic-service",
    "service.version": "1.0.0",
    "service.environment": "development"
})
trace.set_tracer_provider(TracerProvider(resource=resource))

# Configurar exporter OTLP (irá falhar silenciosamente se Jaeger não estiver rodando)
try:
    otlp_exporter = OTLPSpanExporter(endpoint="http://localhost:4317", insecure=True)
    span_processor = BatchSpanProcessor(otlp_exporter)
    trace.get_tracer_provider().add_span_processor(span_processor)
    logger.info("Tracing configurado para basic-service")
except Exception as e:
    logger.warning(f"Não foi possível conectar ao Jaeger: {e}")
    logger.info("Traces serão exibidos no console")

# Instrumentar Flask
FlaskInstrumentor().instrument_app(app)
logger.info("Flask instrumentado")

tracer = trace.get_tracer(__name__)

@app.route("/process")
def process():
    with tracer.start_as_current_span("basic-processing") as span:
        span.set_attribute("operation.type", "basic")
        span.set_attribute("processing.duration", 0.2)
        
        logger.info("Iniciando processamento básico...")
        time.sleep(0.2)  # Simular latência
        
        result = {
            "message": "Processed by Basic Service",
            "service": "basic-service",
            "status": "success"
        }
        
        span.set_attribute("result.status", "success")
        logger.info("Processamento básico concluído")
        
        return jsonify(result)

@app.route("/health")
def health():
    """Endpoint de health check"""
    return jsonify({"status": "healthy", "service": "basic-service"})

@app.route("/")
def index():
    """Endpoint raiz com informações do serviço"""
    return jsonify({
        "service": "basic-service",
        "version": "1.0.0",
        "endpoints": ["/process", "/health"]
    })

if __name__ == "__main__":
    app.run(port=5000)