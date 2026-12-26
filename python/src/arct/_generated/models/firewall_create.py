from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator

from arct._generated.models.firewall_rule_request import FirewallRuleRequest

class FirewallCreate(BaseModel):
    model_config = ConfigDict(extra='forbid', validate_assignment=True)
    name: Annotated[StrictStr, Field(max_length=200)]
    inbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] = None
    outbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] = None
    server_ids: Annotated[list[UUID], Field(max_length=1000)] = None
    labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=100)] = None

    @model_validator(mode='before')
    @classmethod
    def reject_null(cls, value):
        if isinstance(value, dict):
            for key in ['inbound_rules', 'outbound_rules', 'server_ids', 'labels']:
                if key in value and value[key] is None:
                    raise ValueError(f'{key} cannot be null')
        return value
