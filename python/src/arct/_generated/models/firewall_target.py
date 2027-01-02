from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class FirewallTarget(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    id: UUID
    hostname: StrictStr
    ipv4: StrictStr | None
    ipv6_subnet: StrictStr | None
    location: StrictStr
    labels: list[StrictStr]
    via: list[StrictStr]
    status: StrictStr
