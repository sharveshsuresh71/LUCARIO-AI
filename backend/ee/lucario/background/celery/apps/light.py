from lucario.background.celery.apps import app_base
from lucario.background.celery.apps.light import celery_app

celery_app.autodiscover_tasks(
    app_base.filter_task_modules(
        [
            "ee.lucario.background.celery.tasks.doc_permission_syncing",
            "ee.lucario.background.celery.tasks.external_group_syncing",
            "ee.lucario.background.celery.tasks.ttl_management",
            "ee.lucario.background.celery.tasks.log_export",
        ]
    )
)
