from __future__ import annotations

import warnings
from typing import Annotated, Any, Literal
from uuid import UUID
from decimal import Decimal
from pydantic import Field, StrictStr, StrictBool, StrictInt, TypeAdapter
from arct._types import UNSET, Unset
from arct._generated.models import *


class FirewallsApi:
    def __init__(self, client):
        self._client = client


    def create(self, *, name: Annotated[StrictStr, Field(max_length=200)], inbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] | Unset = UNSET, outbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] | Unset = UNSET, server_ids: Annotated[list[UUID | str], Field(max_length=1000)] | Unset = UNSET, labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=100)] | Unset = UNSET) -> Firewall:
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = FirewallCreate.model_validate({k: v for k, v in {'name': name, 'inbound_rules': inbound_rules, 'outbound_rules': outbound_rules, 'server_ids': server_ids, 'labels': labels}.items() if v is not UNSET}).model_dump(exclude_unset=True, mode='python')
        return self._client.request("firewalls_create", "POST", f"/firewalls", query, body, Firewall)


    def delete(self, firewall_id: UUID | str) -> None:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = None
        return self._client.request("firewalls_delete", "DELETE", f"/firewalls/{firewall_id}", query, body, None)


    def get(self, firewall_id: UUID | str) -> Firewall:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = None
        return self._client.request("firewalls_get", "GET", f"/firewalls/{firewall_id}", query, body, Firewall)


    def list_page(self, *, page: Annotated[StrictInt, Field(ge=1, le=100000)] | Unset = UNSET, per_page: Annotated[StrictInt, Field(ge=1, le=100)] | Unset = UNSET) -> PageFirewall:
        query = {k: v for k, v in {'page': page, 'per_page': per_page}.items() if v is not UNSET and v is not None}
        if page is not UNSET and page is not None:
            query['page'] = TypeAdapter(Annotated[StrictInt, Field(ge=1, le=100000)]).validate_python(page)
        if per_page is not UNSET and per_page is not None:
            query['per_page'] = TypeAdapter(Annotated[StrictInt, Field(ge=1, le=100)]).validate_python(per_page)
        body = None
        return self._client.request("firewalls_list", "GET", f"/firewalls", query, body, PageFirewall)


    def replace(self, firewall_id: UUID | str, *, name: Annotated[StrictStr, Field(max_length=200)], inbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)], outbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)], server_ids: Annotated[list[UUID | str], Field(max_length=1000)], labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=100)]) -> Firewall:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = FirewallUpdate.model_validate({k: v for k, v in {'name': name, 'inbound_rules': inbound_rules, 'outbound_rules': outbound_rules, 'server_ids': server_ids, 'labels': labels}.items() if v is not UNSET}).model_dump(exclude_unset=True, mode='python')
        return self._client.request("firewalls_replace", "PUT", f"/firewalls/{firewall_id}", query, body, Firewall)



class AsyncFirewallsApi:
    def __init__(self, client):
        self._client = client


    async def create(self, *, name: Annotated[StrictStr, Field(max_length=200)], inbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] | Unset = UNSET, outbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)] | Unset = UNSET, server_ids: Annotated[list[UUID | str], Field(max_length=1000)] | Unset = UNSET, labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=100)] | Unset = UNSET) -> Firewall:
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = FirewallCreate.model_validate({k: v for k, v in {'name': name, 'inbound_rules': inbound_rules, 'outbound_rules': outbound_rules, 'server_ids': server_ids, 'labels': labels}.items() if v is not UNSET}).model_dump(exclude_unset=True, mode='python')
        return await self._client.request("firewalls_create", "POST", f"/firewalls", query, body, Firewall)


    async def delete(self, firewall_id: UUID | str) -> None:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = None
        return await self._client.request("firewalls_delete", "DELETE", f"/firewalls/{firewall_id}", query, body, None)


    async def get(self, firewall_id: UUID | str) -> Firewall:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = None
        return await self._client.request("firewalls_get", "GET", f"/firewalls/{firewall_id}", query, body, Firewall)


    async def list_page(self, *, page: Annotated[StrictInt, Field(ge=1, le=100000)] | Unset = UNSET, per_page: Annotated[StrictInt, Field(ge=1, le=100)] | Unset = UNSET) -> PageFirewall:
        query = {k: v for k, v in {'page': page, 'per_page': per_page}.items() if v is not UNSET and v is not None}
        if page is not UNSET and page is not None:
            query['page'] = TypeAdapter(Annotated[StrictInt, Field(ge=1, le=100000)]).validate_python(page)
        if per_page is not UNSET and per_page is not None:
            query['per_page'] = TypeAdapter(Annotated[StrictInt, Field(ge=1, le=100)]).validate_python(per_page)
        body = None
        return await self._client.request("firewalls_list", "GET", f"/firewalls", query, body, PageFirewall)


    async def replace(self, firewall_id: UUID | str, *, name: Annotated[StrictStr, Field(max_length=200)], inbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)], outbound_rules: Annotated[list[FirewallRuleRequest], Field(max_length=100)], server_ids: Annotated[list[UUID | str], Field(max_length=1000)], labels: Annotated[list[Annotated[StrictStr, Field(max_length=63)]], Field(max_length=100)]) -> Firewall:
        firewall_id = UUID(str(firewall_id))
        query = {k: v for k, v in {}.items() if v is not UNSET and v is not None}
        body = FirewallUpdate.model_validate({k: v for k, v in {'name': name, 'inbound_rules': inbound_rules, 'outbound_rules': outbound_rules, 'server_ids': server_ids, 'labels': labels}.items() if v is not UNSET}).model_dump(exclude_unset=True, mode='python')
        return await self._client.request("firewalls_replace", "PUT", f"/firewalls/{firewall_id}", query, body, Firewall)
