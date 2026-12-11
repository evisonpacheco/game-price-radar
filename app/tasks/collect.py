from celery import shared_task
from celery.utils.log import get_task_logger

logger = get_task_logger(__name__)

@shared_task(name="app.tasks.collect.enqueue_all")
def enqueue_all() -> int:
    # Por enquanto só prova que o Beat e o Worker conversam
    logger.info("Beat chamou o Worker")
    return 0