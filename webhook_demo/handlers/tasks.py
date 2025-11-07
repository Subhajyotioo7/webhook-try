# tasks.py
from celery import shared_task

@shared_task
def process_event(event_id):
    # load ReceivedEvent, do heavy processing, call APIs, etc.
    pass
