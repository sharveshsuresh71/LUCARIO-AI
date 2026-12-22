from collections.abc import Generator

from ee.lucario.external_permissions.perm_sync_types import (
    FetchAllDocumentsFunction,
    FetchAllDocumentsIdsFunction,
)
from ee.lucario.external_permissions.utils import credential_json, generic_doc_sync
from lucario.access.models import ElementExternalAccess
from lucario.configs.constants import DocumentSource
from lucario.connectors.box.connector import BoxConnector
from lucario.db.models import ConnectorCredentialPair
from lucario.indexing.indexing_heartbeat import IndexingHeartbeatInterface

BOX_DOC_SYNC_TAG = "box_doc_sync"


def box_doc_sync(
    cc_pair: ConnectorCredentialPair,
    fetch_all_existing_docs_fn: FetchAllDocumentsFunction,  # noqa: ARG001
    fetch_all_existing_docs_ids_fn: FetchAllDocumentsIdsFunction,
    callback: IndexingHeartbeatInterface | None = None,
) -> Generator[ElementExternalAccess, None, None]:
    box_connector = BoxConnector(**cc_pair.connector.connector_specific_config)
    box_connector.load_credentials(credential_json(cc_pair))

    yield from generic_doc_sync(
        cc_pair=cc_pair,
        fetch_all_existing_docs_ids_fn=fetch_all_existing_docs_ids_fn,
        callback=callback,
        doc_source=DocumentSource.BOX,
        slim_connector=box_connector,
        label=BOX_DOC_SYNC_TAG,
    )
