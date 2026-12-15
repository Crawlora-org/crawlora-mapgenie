"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class MapGenieClient(CrawloraClient):
    """Synchronous Map Genie API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mapgenie-python/0.1.0')
        super().__init__(*args, **kwargs)

    def games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def map_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-map-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def homepage(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-homepage', params, response_type=response_type, timeout=timeout, headers=headers)

    def map_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-map-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def map_heatmaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-map-heatmaps', params, response_type=response_type, timeout=timeout, headers=headers)

    def map_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-map-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    def page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mapgenie-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMapGenieClient(AsyncCrawloraClient):
    """Asynchronous Map Genie API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mapgenie-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-map-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def homepage(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-homepage', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-map-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map_heatmaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-map-heatmaps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-map-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def checklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-checklist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mapgenie-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)
