from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class AppField(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    label: StrictStr
    value: StrictStr
    secret: StrictBool
    multiline: StrictBool
    qr: StrictBool
    filename: StrictStr | None
