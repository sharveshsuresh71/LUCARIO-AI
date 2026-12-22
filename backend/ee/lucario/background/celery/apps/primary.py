from lucario.background.celery.apps import app_base
from lucario.background.celery.apps.primary import celery_app

celery_app.autodiscover_tasks(
    app_base.filter_task_modules(
        [
            "ee.lucario.background.celery.tasks.hooks",
            "ee.lucario.background.celery.tasks.doc_permission_syncing",
            "ee.lucario.background.celery.tasks.external_group_syncing",
            "ee.lucario.background.celery.tasks.cloud",
            "ee.lucario.background.celery.tasks.ttl_management",
            "ee.lucario.background.celery.tasks.usage_reporting",
            "ee.lucario.background.celery.tasks.license_notifications",
            "ee.lucario.background.celery.tasks.license_reclaim",
            "ee.lucario.background.celery.tasks.log_export",
            "ee.lucario.background.celery.tasks.sso_domain_revalidation",
        ]
    )
)
