"""Cloud SSO: keep login-domain routing from outliving its proof.

Runs per tenant on a schedule. Re-projects the workspace's claimed domains (so a
failed on-save projection self-heals) and drops verification for any verified
domain whose DNS TXT proof no longer resolves.
"""

from celery import shared_task

from ee.lucario.auth.sso_domain_verification import revalidate_tenant_domains
from ee.lucario.db.tenant_sso_domain import reproject_tenant_login_domains
from lucario.configs.app_configs import JOB_TIMEOUT
from lucario.configs.constants import LucarioCeleryTask
from lucario.utils.logger import setup_logger

logger = setup_logger()


@shared_task(
    name=LucarioCeleryTask.REVALIDATE_SSO_DOMAINS_TASK,
    ignore_result=True,
    soft_time_limit=JOB_TIMEOUT,
    trail=False,
)
def revalidate_sso_domains_task(*, tenant_id: str) -> None:
    """Fanned out per tenant by cloud_beat_task_generator. The re-projection is
    isolated so its failure can't skip the DNS re-check, which is the part that
    drops routing for a domain whose proof is gone."""
    try:
        reproject_tenant_login_domains(tenant_id)
    except Exception:
        logger.exception("Failed to re-project login domains for %s", tenant_id)
    revalidate_tenant_domains(tenant_id)
