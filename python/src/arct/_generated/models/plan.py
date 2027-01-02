from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictBool, StrictInt, StrictStr, model_validator


class Plan(BaseModel):
    model_config = ConfigDict(extra='allow', validate_assignment=True)
    slug: StrictStr
    name: StrictStr
    location: StrictStr
    datacenters: list[StrictStr] | None = None
    tier: StrictStr
    cpu_cores: StrictInt
    ram_gb: StrictInt
    storage_gb: StrictInt
    bandwidth_tb: StrictInt
    network_speed_gbps: StrictInt | None
    price_monthly: Decimal
    datacenter_prices: dict[str, Any]
    in_stock: StrictBool
    backups_available: StrictBool
    ipv6_available: StrictBool = None
    apps_available: StrictBool = None
    user_data_available: StrictBool = None

    @model_validator(mode='before')
    @classmethod
    def reject_null(cls, value):
        if isinstance(value, dict):
            for key in ['ipv6_available', 'apps_available', 'user_data_available']:
                if key in value and value[key] is None:
                    raise ValueError(f'{key} cannot be null')
        return value
