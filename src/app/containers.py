from app.config import load_config
from dependency_injector import containers, providers
from dotenv import load_dotenv
from aiokafka import AIOKafkaConsumer, AIOKafkaProducer
from src.app.kafka.client import KafkaClient

from app.s3.client.client import S3Client
from app.converter.converter import PDFConverter

load_dotenv()

class ApplicationContainer(containers.DeclarativeContainer):
    """Контейнер с различными зависимостями приложения."""

    config = load_config()

    wiring_config = containers.WiringConfiguration(packages=['app'], modules=['app.containers'])

    s3_client = providers.Resource(S3Client, config.storage)
    file_converter = providers.Resource(PDFConverter)

    async def _init__consumer():
        _consumer = AIOKafkaConsumer('start_topic', bootstrap_servers='localhost:9092')
        return _consumer

    _producer = providers.Resource(AIOKafkaProducer, bootstrap_servers='localhost:9092')
    _consumer = providers.Resource(AIOKafkaConsumer, 'post_processing', bootstrap_servers='localhost:9092')
    kafka_client = providers.Resource(KafkaClient, _consumer, s3_client, file_converter, _producer)