from lucario.background.celery.apps import app_base
from lucario.background.celery.apps.monitoring import celery_app

celery_app.autodiscover_tasks(
    app_base.filter_task_modules(
        [
            "ee.lucario.background.celery.tasks.tenant_provisioning",
            "ee.lucario.background.celery.tasks.log_export",
        ]
    )
)
