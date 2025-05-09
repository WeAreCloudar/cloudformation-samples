# DO NOT modify this file by hand, changes will be overwritten
from dataclasses import dataclass

from cloudformation_cli_python_lib.interface import (
    BaseModel,
    BaseResourceHandlerRequest,
)
from cloudformation_cli_python_lib.recast import recast_object
from cloudformation_cli_python_lib.utils import deserialize_list

import sys
from inspect import getmembers, isclass
from typing import (
    AbstractSet,
    Any,
    Generic,
    Mapping,
    MutableMapping,
    Optional,
    Sequence,
    Type,
    TypeVar,
)

T = TypeVar("T")


def set_or_none(value: Optional[Sequence[T]]) -> Optional[AbstractSet[T]]:
    if value:
        return set(value)
    return None


@dataclass
class ResourceHandlerRequest(BaseResourceHandlerRequest):
    # pylint: disable=invalid-name
    desiredResourceState: Optional["ResourceModel"]
    previousResourceState: Optional["ResourceModel"]
    typeConfiguration: Optional["TypeConfigurationModel"]


@dataclass
class ResourceModel(BaseModel):
    TypeName: Optional[str]
    JmesPathQuery: Optional[str]
    ResourceLookupRoleArn: Optional[str]
    ResourceModel: Optional[str]
    LookupSerialNumber: Optional[str]
    Tags: Optional[MutableMapping[str, str]]
    ResourceLookupId: Optional[str]
    ResourceIdentifier: Optional[str]
    ResourceProperties: Optional[str]

    @classmethod
    def _deserialize(
        cls: Type["_ResourceModel"],
        json_data: Optional[Mapping[str, Any]],
    ) -> Optional["_ResourceModel"]:
        if not json_data:
            return None
        dataclasses = {n: o for n, o in getmembers(sys.modules[__name__]) if isclass(o)}
        recast_object(cls, json_data, dataclasses)
        return cls(
            TypeName=json_data.get("TypeName"),
            JmesPathQuery=json_data.get("JmesPathQuery"),
            ResourceLookupRoleArn=json_data.get("ResourceLookupRoleArn"),
            ResourceModel=json_data.get("ResourceModel"),
            LookupSerialNumber=json_data.get("LookupSerialNumber"),
            Tags=json_data.get("Tags"),
            ResourceLookupId=json_data.get("ResourceLookupId"),
            ResourceIdentifier=json_data.get("ResourceIdentifier"),
            ResourceProperties=json_data.get("ResourceProperties"),
        )


# work around possible type aliasing issues when variable has same name as a model
_ResourceModel = ResourceModel


@dataclass
class TypeConfigurationModel(BaseModel):

    @classmethod
    def _deserialize(
        cls: Type["_TypeConfigurationModel"],
        json_data: Optional[Mapping[str, Any]],
    ) -> Optional["_TypeConfigurationModel"]:
        if not json_data:
            return None
        return cls(
        )


# work around possible type aliasing issues when variable has same name as a model
_TypeConfigurationModel = TypeConfigurationModel


