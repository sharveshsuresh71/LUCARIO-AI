from fastapi import APIRouter, Depends

from ee.lucario.auth.users import current_cloud_superuser
from lucario.background.celery.apps.client import celery_app as client_app
from lucario.configs.constants import LucarioCeleryTask
from lucario.db.models import User
from lucario.evals.models import EvalConfigurationOptions
from lucario.server.evals.models import EvalRunAck
from lucario.utils.logger import setup_logger

logger = setup_logger()

router = APIRouter(prefix="/evals")


@router.post("/eval_run", response_model=EvalRunAck)
def eval_run(
    request: EvalConfigurationOptions,
    user: User = Depends(current_cloud_superuser),  # noqa: ARG001
) -> EvalRunAck:
    """
    Run an evaluation with the given message and optional dataset.
    This endpoint requires a valid API key for authentication.
    """
    client_app.send_task(
        LucarioCeleryTask.EVAL_RUN_TASK,
        kwargs={
            "configuration_dict": request.model_dump(),
        },
    )
    return EvalRunAck(success=True)
