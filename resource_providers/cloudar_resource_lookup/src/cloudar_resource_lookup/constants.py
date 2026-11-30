"""Constants for the resource."""
TYPE_NAME = "AwsCommunity::Account::AlternateContact"

"""
Defines a namespace to prepend to PRIMARY_IDENTIFIER_NAME that, in
conjunction with PRIMARY_IDENTIFIER_NAMESPACE, should be used in
PRIMARY_IDENTIFIER_PREFIX to compose the names of AWS Systems Manager
Parameter Store parameter resources that this resource type uses to persist
lookup results in the user account. With Parameter Store as the backing
resource type, PRIMARY_IDENTIFIER_NAMESPACE should be composed using a
parameter hierarchy
(https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-hierarchies.html)
to help with organizing parameters consistently. Choose the following pattern
for PRIMARY_IDENTIFIER_NAMESPACE:
/CloudFormation/service-provider/service-name/data-type-name
"""
PRIMARY_IDENTIFIER_NAMESPACE = "/CloudFormation/Cloudar/Resource/Lookup"

"""
Defines a name for the primary identifier segment, that can be appended to 
the PRIMARY_IDENTIFIER_NAMESPACE hierarchy.
"""
PRIMARY_IDENTIFIER_NAME = "resource-lookup-id"

"""
Defines the full prefix for the primary identifier, to create the name of AWS
Systems Manager Parameter Store parameter resources that the implementation
of this resource type creates in the user's account to persist lookup
results. The value for PRIMARY_IDENTIFIER_PREFIX should be following this
pattern:

PRIMARY_IDENTIFIER_NAMESPACE/PRIMARY_IDENTIFIER_NAME.
"""
PRIMARY_IDENTIFIER_PREFIX = PRIMARY_IDENTIFIER_NAMESPACE + "/" + PRIMARY_IDENTIFIER_NAME

""""
The maximum lenght the random part of the identifier can be.

This is the maximum length of an SSM Parameter Name (2048), minus the length of
the prefix, minus 1 for an extra seperator
"""
MAX_IDENTIFIER_LENGTH = 2048 - len(PRIMARY_IDENTIFIER_PREFIX) - 1
