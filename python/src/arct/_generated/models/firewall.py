from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator

from arct._generated.models.firewall_rule import FirewallRule
from arct._generated.models.firewall_target import FirewallTarget

class Firewall(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    id: UUID
    name: StrictStr
    status: StrictStr
    partial: StrictBool
    inbound_rules: list[FirewallRule]
    outbound_rules: list[FirewallRule]
    server_ids: list[UUID]
    labels: list[StrictStr]
    server_count: StrictInt
    servers: list[FirewallTarget] | None
    created_at: datetime
    updated_at: datetime
