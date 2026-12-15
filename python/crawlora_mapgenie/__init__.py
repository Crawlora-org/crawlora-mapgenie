"""Typed Map Genie client for the Crawlora hosted API."""

from .platform import MapGenieClient, AsyncMapGenieClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MapGenieClient
AsyncClient = AsyncMapGenieClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Map Genie'
PLATFORM = 'mapgenie'
CONTRACT_REVISION = 'sha256:a0052a625705e5f8388b3039f22e958c43492cfe90e5ca24d21da230dc235711'

__all__ = [
    "MapGenieClient", "AsyncMapGenieClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
