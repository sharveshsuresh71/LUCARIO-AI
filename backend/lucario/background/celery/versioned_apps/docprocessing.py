"""Factory stub for running celery worker / celery beat."""

from celery import Celery

from lucario.utils.variable_functionality import (
    fetch_versioned_implementation,
    set_is_ee_based_on_env_variable,
)

set_is_ee_based_on_env_variable()
app: Celery = fetch_versioned_implementation(
    "lucario.background.celery.apps.docprocessing",
    "celery_app",
)
