// Generated file.
import * as runtime from '../runtime.js';
import type {
    ErrorResponse,
    Firewall,
    FirewallCreate,
    FirewallUpdate,
    PageFirewall,
    PageServerFirewall,
} from '../models/index.js';

export interface FirewallsCreateRequest {

    firewallCreate: FirewallCreate;
}

export interface FirewallsDeleteRequest {

    firewallId: string;
}

export interface FirewallsGetRequest {

    firewallId: string;
}

export interface FirewallsListRequest {

    page?: number;

    perPage?: number;
}

export interface FirewallsReplaceRequest {

    firewallId: string;

    firewallUpdate: FirewallUpdate;
}

export interface ServersFirewallsRequest {

    serverId: string;

    page?: number;

    perPage?: number;
}

export class FirewallsApi extends runtime.BaseAPI {


    async firewallsCreateRequestOpts(requestParameters: FirewallsCreateRequest): Promise<runtime.RequestOpts> {
        if (requestParameters['firewallCreate'] == null) {
            throw new runtime.RequiredError(
                'firewallCreate',
                'Required parameter "firewallCreate" was null or undefined when calling firewallsCreate().'
            );
        }

        const queryParameters: any = {};

        const headerParameters: runtime.HTTPHeaders = {};

        headerParameters['Content-Type'] = 'application/json';

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/firewalls`;

        return {
            path: urlPath,
            method: 'POST',
            headers: headerParameters,
            query: queryParameters,
            body: requestParameters['firewallCreate'],
        };
    }


    async firewallsCreateRaw(requestParameters: FirewallsCreateRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<Firewall>> {
        const requestOptions = await this.firewallsCreateRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.JSONApiResponse(response);
    }


    async firewallsCreate(requestParameters: FirewallsCreateRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<Firewall> {
        const response = await this.firewallsCreateRaw(requestParameters, initOverrides);
        return await response.value();
    }


    async firewallsDeleteRequestOpts(requestParameters: FirewallsDeleteRequest): Promise<runtime.RequestOpts> {
        if (requestParameters['firewallId'] == null) {
            throw new runtime.RequiredError(
                'firewallId',
                'Required parameter "firewallId" was null or undefined when calling firewallsDelete().'
            );
        }

        const queryParameters: any = {};

        const headerParameters: runtime.HTTPHeaders = {};

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/firewalls/{firewall_id}`;
        urlPath = urlPath.replace('{firewall_id}', encodeURIComponent(String(requestParameters['firewallId'])));

        return {
            path: urlPath,
            method: 'DELETE',
            headers: headerParameters,
            query: queryParameters,
        };
    }


    async firewallsDeleteRaw(requestParameters: FirewallsDeleteRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<void>> {
        const requestOptions = await this.firewallsDeleteRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.VoidApiResponse(response);
    }


    async firewallsDelete(requestParameters: FirewallsDeleteRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<void> {
        await this.firewallsDeleteRaw(requestParameters, initOverrides);
    }


    async firewallsGetRequestOpts(requestParameters: FirewallsGetRequest): Promise<runtime.RequestOpts> {
        if (requestParameters['firewallId'] == null) {
            throw new runtime.RequiredError(
                'firewallId',
                'Required parameter "firewallId" was null or undefined when calling firewallsGet().'
            );
        }

        const queryParameters: any = {};

        const headerParameters: runtime.HTTPHeaders = {};

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/firewalls/{firewall_id}`;
        urlPath = urlPath.replace('{firewall_id}', encodeURIComponent(String(requestParameters['firewallId'])));

        return {
            path: urlPath,
            method: 'GET',
            headers: headerParameters,
            query: queryParameters,
        };
    }


    async firewallsGetRaw(requestParameters: FirewallsGetRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<Firewall>> {
        const requestOptions = await this.firewallsGetRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.JSONApiResponse(response);
    }


    async firewallsGet(requestParameters: FirewallsGetRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<Firewall> {
        const response = await this.firewallsGetRaw(requestParameters, initOverrides);
        return await response.value();
    }


    async firewallsListRequestOpts(requestParameters: FirewallsListRequest): Promise<runtime.RequestOpts> {
        const queryParameters: any = {};

        if (requestParameters['page'] != null) {
            queryParameters['page'] = requestParameters['page'];
        }

        if (requestParameters['perPage'] != null) {
            queryParameters['per_page'] = requestParameters['perPage'];
        }

        const headerParameters: runtime.HTTPHeaders = {};

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/firewalls`;

        return {
            path: urlPath,
            method: 'GET',
            headers: headerParameters,
            query: queryParameters,
        };
    }


    async firewallsListRaw(requestParameters: FirewallsListRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<PageFirewall>> {
        const requestOptions = await this.firewallsListRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.JSONApiResponse(response);
    }


    async firewallsList(requestParameters: FirewallsListRequest = {}, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<PageFirewall> {
        const response = await this.firewallsListRaw(requestParameters, initOverrides);
        return await response.value();
    }


    async firewallsReplaceRequestOpts(requestParameters: FirewallsReplaceRequest): Promise<runtime.RequestOpts> {
        if (requestParameters['firewallId'] == null) {
            throw new runtime.RequiredError(
                'firewallId',
                'Required parameter "firewallId" was null or undefined when calling firewallsReplace().'
            );
        }

        if (requestParameters['firewallUpdate'] == null) {
            throw new runtime.RequiredError(
                'firewallUpdate',
                'Required parameter "firewallUpdate" was null or undefined when calling firewallsReplace().'
            );
        }

        const queryParameters: any = {};

        const headerParameters: runtime.HTTPHeaders = {};

        headerParameters['Content-Type'] = 'application/json';

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/firewalls/{firewall_id}`;
        urlPath = urlPath.replace('{firewall_id}', encodeURIComponent(String(requestParameters['firewallId'])));

        return {
            path: urlPath,
            method: 'PUT',
            headers: headerParameters,
            query: queryParameters,
            body: requestParameters['firewallUpdate'],
        };
    }


    async firewallsReplaceRaw(requestParameters: FirewallsReplaceRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<Firewall>> {
        const requestOptions = await this.firewallsReplaceRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.JSONApiResponse(response);
    }


    async firewallsReplace(requestParameters: FirewallsReplaceRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<Firewall> {
        const response = await this.firewallsReplaceRaw(requestParameters, initOverrides);
        return await response.value();
    }


    async serversFirewallsRequestOpts(requestParameters: ServersFirewallsRequest): Promise<runtime.RequestOpts> {
        if (requestParameters['serverId'] == null) {
            throw new runtime.RequiredError(
                'serverId',
                'Required parameter "serverId" was null or undefined when calling serversFirewalls().'
            );
        }

        const queryParameters: any = {};

        if (requestParameters['page'] != null) {
            queryParameters['page'] = requestParameters['page'];
        }

        if (requestParameters['perPage'] != null) {
            queryParameters['per_page'] = requestParameters['perPage'];
        }

        const headerParameters: runtime.HTTPHeaders = {};

        if (this.configuration && this.configuration.accessToken) {
            const token = this.configuration.accessToken;
            const tokenString = await token("bearerAuth", []);

            if (tokenString) {
                headerParameters["Authorization"] = `Bearer ${tokenString}`;
            }
        }

        let urlPath = `/servers/{server_id}/firewalls`;
        urlPath = urlPath.replace('{server_id}', encodeURIComponent(String(requestParameters['serverId'])));

        return {
            path: urlPath,
            method: 'GET',
            headers: headerParameters,
            query: queryParameters,
        };
    }


    async serversFirewallsRaw(requestParameters: ServersFirewallsRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<runtime.ApiResponse<PageServerFirewall>> {
        const requestOptions = await this.serversFirewallsRequestOpts(requestParameters);
        const response = await this.request(requestOptions, initOverrides);

        return new runtime.JSONApiResponse(response);
    }


    async serversFirewalls(requestParameters: ServersFirewallsRequest, initOverrides?: RequestInit | runtime.InitOverrideFunction): Promise<PageServerFirewall> {
        const response = await this.serversFirewallsRaw(requestParameters, initOverrides);
        return await response.value();
    }

}
