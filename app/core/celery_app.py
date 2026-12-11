from celery import Celery
import celery
from celery.schedules import crontab

from app.core.config import settings

celery_app = Celery(
    "radar",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["app.tasks.collect"],
)

# O Beat só enfileira; quem decide o que coletar é a Task, olhando o banco.
# Assim jogo novo não exige mexer em agendamento

celery_app.conf.beat_schedule = {
    "enqueue-collections": {
        "task": "app.tasks.collect.enqueue_all",
        "schedule": crontab(minute="*/1"),
    },
}