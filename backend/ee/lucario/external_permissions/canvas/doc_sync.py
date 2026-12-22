from collections.abc import Generator

from ee.lucario.external_permissions.perm_sync_types import (
    FetchAllDocumentsFunction,
    FetchAllDocumentsIdsFunction,
)
from ee.lucario.external_permissions.utils import credential_json, generic_doc_sync
from lucario.access.models import ElementExternalAccess
from lucario.configs.constants import DocumentSource
from lucario.connectors.canvas.connector import CanvasConnector
from lucario.db.models import ConnectorCredentialPair
from lucario.indexing.indexing_heartbeat import IndexingHeartbeatInterface

CANVAS_DOC_SYNC_TAG = "canvas_doc_sync"


def canvas_doc_sync(
    cc_pair: ConnectorCredentialPair,
    fetch_all_existing_docs_fn: FetchAllDocumentsFunction,  # noqa: ARG001
    fetch_all_existing_docs_ids_fn: FetchAllDocumentsIdsFunction,
    callback: IndexingHeartbeatInterface | None = None,
) -> Generator[ElementExternalAccess, None, None]:
    canvas_connector = CanvasConnector(**cc_pair.connector.connector_specific_config)
    canvas_connector.load_credentials(credential_json(cc_pair))

    yield from generic_doc_sync(
        cc_pair=cc_pair,
        fetch_all_existing_docs_ids_fn=fetch_all_existing_docs_ids_fn,
        callback=callback,
        doc_source=DocumentSource.CANVAS,
        slim_connector=canvas_connector,
        label=CANVAS_DOC_SYNC_TAG,
    )
