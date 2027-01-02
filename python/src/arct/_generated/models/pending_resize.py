from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class PendingResize(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    id: UUID
    kind: StrictStr = None
    to_period: StrictStr | None = None
    to_plan: StrictStr
    amount: Decimal
    status: StrictStr
    created_at: datetime | None

    @model_validator(mode='before')
    @classmethod
    def reject_null(cls, value):
        if isinstance(value, dict):
            for key in ['kind']:
                if key in value and value[key] is None:
                    raise ValueError(f'{key} cannot be null')
        return value
