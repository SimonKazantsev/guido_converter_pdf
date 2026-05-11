from aiokafka import AIOKafkaConsumer, AIOKafkaProducer, ConsumerRecord
import asyncio
from app.enum import TaskStatusesEnum
import json
from app.s3.client.client import S3Client
from app.converter.converter import PDFConverter

class KafkaClient:
    
    def __init__(
            self,
            consumer: AIOKafkaConsumer,
            s3_client: S3Client,
            converter: PDFConverter,
            producer: AIOKafkaProducer,
        ):
        self._consumer = consumer
        self._s3_client = s3_client
        self._converter = converter
        self._producer = producer
    
    async def process_message(self, message: ConsumerRecord):
        payload = json.loads(message.value.decode())
        original_filename = payload["original_filename"]
        key = payload['key']
        await self._s3_client.get_object(key)
        # output_ly = self._converter.convert_musicxml_to_lilypond(key)
        # output_pdf = self._converter.compile_lilypond_to_pdf(output_ly)
        # self._s3_client.upload_file(output_pdf)
        await self._producer.send(
            'notification',
            json.dumps({
                "task_id": payload["task_id"],
                "user_id": payload["user_id"],
                # "key": output_pdf,
                "original_filename": original_filename,
                "status": TaskStatusesEnum.completed.value
            }).encode('utf-8')
        )

    async def process_queue(self,):
        async for message in self._consumer:
            asyncio.create_task(self.process_message(message))