"""
Utilitários comuns para os exercícios Jaeger
"""
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def setup_tracing(service_name: str, endpoint: str = "http://localhost:4317") -> None:
    """
    Configura tracing OpenTelemetry para um serviço
    
    Args:
        service_name: Nome do serviço
        endpoint: Endpoint do Jaeger (default: http://localhost:4317)
    """
    try:
        # Configurar resource
        resource = Resource(attributes={
            SERVICE_NAME: service_name,
            "service.version": "1.0.0",
            "service.environment": "development"
        })
        
        # Configurar tracer provider
        trace.set_tracer_provider(TracerProvider(resource=resource))
        
        # Configurar exporter OTLP
        otlp_exporter = OTLPSpanExporter(
            endpoint=endpoint,
            insecure=True
        )
        
        # Adicionar span processor
        span_processor = BatchSpanProcessor(otlp_exporter)
        trace.get_tracer_provider().add_span_processor(span_processor)
        
        logger.info(f"✅ Tracing configurado para {service_name}")
        
    except Exception as e:
        logger.error(f"❌ Erro ao configurar tracing: {e}")
        raise

def instrument_flask_app(app):
    """
    Instrumenta aplicação Flask
    
    Args:
        app: Instância Flask
    """
    try:
        FlaskInstrumentor().instrument_app(app)
        logger.info("✅ Flask instrumentado")
    except Exception as e:
        logger.error(f"❌ Erro ao instrumentar Flask: {e}")
        raise

def instrument_requests():
    """Instrumenta biblioteca requests"""
    try:
        RequestsInstrumentor().instrument()
        logger.info("✅ Requests instrumentado")
    except Exception as e:
        logger.error(f"❌ Erro ao instrumentar requests: {e}")
        raise

def get_tracer(name: str):
    """
    Retorna tracer para o módulo
    
    Args:
        name: Nome do módulo (__name__)
    
    Returns:
        Tracer instance
    """
    return trace.get_tracer(name)

def create_span_with_attributes(tracer, span_name: str, attributes: dict = None):
    """
    Cria span com atributos
    
    Args:
        tracer: Tracer instance
        span_name: Nome do span
        attributes: Dicionário de atributos
    
    Returns:
        Span context manager
    """
    span = tracer.start_as_current_span(span_name)
    
    if attributes:
        for key, value in attributes.items():
            span.set_attribute(key, value)
    
    return span