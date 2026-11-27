import os
from celery import Celery

# Set the default Django settings module
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'project.settings'
)

# Create Celery application
app = Celery('project')

# Load configuration from Django settings
app.config_from_object(
    'django.conf:settings',
    namespace='CELERY'
)

# Automatically discover tasks.py in installed apps
app.autodiscover_tasks()