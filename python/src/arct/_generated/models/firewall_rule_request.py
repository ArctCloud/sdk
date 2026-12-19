from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class FirewallRuleRequest(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    action: StrictStr = None
    protocol: Annotated[StrictStr, Field(max_length=16)]
    ports: Annotated[StrictStr, Field(max_length=64)] = None
    addresses: Annotated[list[Annotated[StrictStr, Field(max_length=64)]], Field(max_length=1000)] = None
    server_ids: Annotated[list[UUID], Field(max_length=1000)] = None
    labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=1000)] = None

    @model_validator(mode='before')
    @classmethod
    def reject_null(cls, value):
        if isinstance(value, dict):
            for key in ['action', 'ports', 'addresses', 'server_ids', 'labels']:
                if key in value and value[key] is None:
                    raise ValueError(f'{key} cannot be null')
        return value
