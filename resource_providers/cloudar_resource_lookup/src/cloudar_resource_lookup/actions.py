"""Actions executed by the resource."""
from typing import Mapping

from cloudformation_cli_python_lib import SessionProxy
from cloudformation_cli_python_lib.exceptions import (
    AlreadyExists,
    InvalidRequest,
    AccessDenied,
    Throttling,
    ServiceInternalError,
    NotFound,
)

from .constants import TYPE_NAME
from .models import ResourceModel


def create(session: SessionProxy, model: ResourceModel):
    """Create a resource based on the model"""
    return _query(session, model)

def _query(session: SessionProxy, model: ResourceModel)

    ccapi = session.client("cloudcontrol")

    for page in ccapi.get_paginator('list_resources').paginate(
        TypeName=model.TypeName,
        RoleArn=model.ResourceLookupRoleArn,
        ResourceModel=model.ResourceModel,
    )["ResourceDescriptions"]:
        for
