"""Main entrypoints."""
import logging
from typing import Any, MutableMapping, Optional
from cloudformation_cli_python_lib import (
    Action,
    OperationStatus,
    ProgressEvent,
    Resource,
    SessionProxy,
    identifier_utils,
)
from cloudformation_cli_python_lib.exceptions import InternalFailure, InvalidRequest

from .actions import create, update, delete, get_identifier, read
from .constants import TYPE_NAME, MAX_IDENTIFIER_LENGTH
from .models import ResourceHandlerRequest, ResourceModel

# Use this logger to forward log messages to CloudWatch Logs.
LOG = logging.getLogger(__name__)

resource = Resource(TYPE_NAME, ResourceModel)
test_entrypoint = resource.test_entrypoint


@resource.handler(Action.CREATE)
def create_handler(
    session: Optional[SessionProxy],
    request: ResourceHandlerRequest,
    callback_context: MutableMapping[str, Any],  # pylint:disable=unused-argument
) -> ProgressEvent:
    """Create handler."""
    if not isinstance(session, SessionProxy):
        raise InternalFailure("Session is not a SessionProxy")

    model = create(session, request.desiredResourceState)
    return ProgressEvent(status=OperationStatus.SUCCESS, resourceModel=model)
