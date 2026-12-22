from datetime import timedelta
from typing import Any

from ee.lucario.configs.app_configs import CHECK_TTL_MANAGEMENT_TASK_FREQUENCY_IN_HOURS
from lucario.background.celery.tasks.beat_schedule import (
    BEAT_EXPIRES_DEFAULT,
    generate_cloud_tasks,
)
from lucario.background.celery.tasks.beat_schedule import (
    beat_cloud_tasks as base_beat_system_tasks,
)
from lucario.background.celery.tasks.beat_schedule import (
    beat_task_templates as base_beat_task_templates,
)
from lucario.background.celery.tasks.beat_schedule import (
    get_tasks_to_schedule as base_get_tasks_to_schedule,
)
from lucario.configs.constants import (
    LucarioCeleryPriority,
    LucarioCeleryQueues,
    LucarioCeleryTask,
)
from shared_configs.configs import MULTI_TENANT

ee_beat_system_tasks: list[dict] = []

ee_beat_task_templates: list[dict] = [
    {
        "name": "autogenerate-usage-report",
        "task": LucarioCeleryTask.GENERATE_USAGE_REPORT_TASK,
        "schedule": timedelta(days=30),
        "options": {
            "priority": LucarioCeleryPriority.MEDIUM,
            "expires": BEAT_EXPIRES_DEFAULT,
        },
    },
    {
        "name": "check-ttl-management",
        "task": LucarioCeleryTask.CHECK_TTL_MANAGEMENT_TASK,
        "schedule": timedelta(hours=CHECK_TTL_MANAGEMENT_TASK_FREQUENCY_IN_HOURS),
        "options": {
            "priority": LucarioCeleryPriority.MEDIUM,
            "expires": BEAT_EXPIRES_DEFAULT,
        },
    },
    {
        "name": "export-query-history-cleanup-task",
        "task": LucarioCeleryTask.EXPORT_QUERY_HISTORY_CLEANUP_TASK,
        "schedule": timedelta(hours=1),
        "options": {
            "priority": LucarioCeleryPriority.MEDIUM,
            "expires": BEAT_EXPIRES_DEFAULT,
            "queue": LucarioCeleryQueues.CSV_GENERATION,
        },
    },
    {
        "name": "revalidate-sso-domains",
        "task": LucarioCeleryTask.REVALIDATE_SSO_DOMAINS_TASK,
        "schedule": timedelta(hours=6),
        "options": {
            "priority": LucarioCeleryPriority.LOW,
            "expires": BEAT_EXPIRES_DEFAULT,
            # Revoking stale routing is a security cleanup, so it must reach
            # gated workspaces too, not just active ones.
            "skip_gated": False,
        },
    },
]

ee_tasks_to_schedule: list[dict] = []

if not MULTI_TENANT:
    ee_tasks_to_schedule = [
        {
            "name": "hook-execution-log-cleanup",
            "task": LucarioCeleryTask.HOOK_EXECUTION_LOG_CLEANUP_TASK,
            "schedule": timedelta(days=1),
            "options": {
                "priority": LucarioCeleryPriority.LOW,
                "expires": BEAT_EXPIRES_DEFAULT,
            },
        },
        {
            "name": "check-license-expiry-notifications",
            "task": LucarioCeleryTask.CHECK_LICENSE_EXPIRY_NOTIFICATIONS,
            "schedule": timedelta(days=1),
            "options": {
                "priority": LucarioCeleryPriority.MEDIUM,
                "expires": BEAT_EXPIRES_DEFAULT,
            },
        },
        {
            "name": "autogenerate-usage-report",
            "task": LucarioCeleryTask.GENERATE_USAGE_REPORT_TASK,
            "schedule": timedelta(days=30),  # TODO: change this to config flag
            "options": {
                "priority": LucarioCeleryPriority.MEDIUM,
                "expires": BEAT_EXPIRES_DEFAULT,
            },
        },
        {
            "name": "check-ttl-management",
            "task": LucarioCeleryTask.CHECK_TTL_MANAGEMENT_TASK,
            "schedule": timedelta(hours=CHECK_TTL_MANAGEMENT_TASK_FREQUENCY_IN_HOURS),
            "options": {
                "priority": LucarioCeleryPriority.MEDIUM,
                "expires": BEAT_EXPIRES_DEFAULT,
            },
        },
        {
            "name": "export-query-history-cleanup-task",
            "task": LucarioCeleryTask.EXPORT_QUERY_HISTORY_CLEANUP_TASK,
            "schedule": timedelta(hours=1),
            "options": {
                "priority": LucarioCeleryPriority.MEDIUM,
                "expires": BEAT_EXPIRES_DEFAULT,
                "queue": LucarioCeleryQueues.CSV_GENERATION,
            },
        },
        # Log export is rejected in multi-tenant deployments, so its cleanup
        # only needs to run here.
        {
            "name": "export-logs-cleanup-task",
            "task": LucarioCeleryTask.EXPORT_LOGS_CLEANUP_TASK,
            "schedule": timedelta(hours=1),
            "options": {
                "priority": LucarioCeleryPriority.LOW,
                "expires": BEAT_EXPIRES_DEFAULT,
                # Cleanup belongs on the heavy worker; it shares the queue the
                # query-history cleanup uses rather than minting a new one,
                # which would require deployment changes.
                "queue": LucarioCeleryQueues.CSV_GENERATION,
            },
        },
    ]


def get_cloud_tasks_to_schedule(beat_multiplier: float) -> list[dict[str, Any]]:
    beat_system_tasks = ee_beat_system_tasks + base_beat_system_tasks
    beat_task_templates = ee_beat_task_templates + base_beat_task_templates
    cloud_tasks = generate_cloud_tasks(
        beat_system_tasks, beat_task_templates, beat_multiplier
    )
    return cloud_tasks


def get_tasks_to_schedule() -> list[dict[str, Any]]:
    return ee_tasks_to_schedule + base_get_tasks_to_schedule()
