from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator

from arct._generated.models.app_field import AppField

class ServerAppDetails(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    slug: StrictStr
    name: StrictStr
    status: StrictStr | None
    credentials: StrictStr | None = None
    credentials_expires_at: datetime | None = None
    credentials_viewed_at: datetime | None = None
    fields: list[AppField]
    notes: list[StrictStr]
    ports: list[StrictStr]
    firewall_note: StrictBool
    secret_labels: list[StrictStr]
