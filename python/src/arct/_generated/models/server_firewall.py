from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class ServerFirewall(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    id: UUID
    name: StrictStr
    status: StrictStr
    inbound_rule_count: StrictInt
    outbound_rule_count: StrictInt
    via: list[StrictStr]
