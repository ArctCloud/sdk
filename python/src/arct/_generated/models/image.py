from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class Image(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    id: UUID
    name: StrictStr
    version: StrictStr
    display_name: StrictStr
    location: StrictStr
    allowed_plans: list[StrictStr]
    datacenters: list[StrictStr] = None
    apps: list[StrictStr]
    user_data: StrictBool

    @model_validator(mode='before')
    @classmethod
    def reject_null(cls, value):
        if isinstance(value, dict):
            for key in ['datacenters']:
                if key in value and value[key] is None:
                    raise ValueError(f'{key} cannot be null')
        return value
