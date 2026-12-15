from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelMapgenieSitemap = TypedDict('ModelMapgenieSitemap', {
    'urls': NotRequired[list[ModelMapgenieSitemapUrl]],
}, total=False)

ModelMapgenieSitemapUrl = TypedDict('ModelMapgenieSitemapUrl', {
    'lastmod': NotRequired[str],
    'priority': NotRequired[float],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMapgeniePage = TypedDict('ModelMapgeniePage', {
    'content_html': NotRequired[str],
    'description': NotRequired[str],
    'heading': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelMapgenieSearchResponse = TypedDict('ModelMapgenieSearchResponse', {
    'locations': NotRequired[list[int]],
    'notes': NotRequired[list[int]],
}, total=False)

ModelMapgenieHeatmapsResponse = TypedDict('ModelMapgenieHeatmapsResponse', {
    'heatmaps': NotRequired[list[ModelMapgenieHeatmap]],
    'map_id': NotRequired[int],
}, total=False)

ModelMapgenieHeatmap = TypedDict('ModelMapgenieHeatmap', {
    'data': NotRequired[dict[str, Any]],
    'description': NotRequired[str],
    'id': NotRequired[int],
    'ign_link': NotRequired[str],
    'image_url': NotRequired[str],
    'kind': NotRequired[str],
    'label': NotRequired[str],
    'order': NotRequired[int],
    'premium': NotRequired[bool],
    'style': NotRequired[dict[str, Any]],
    'tile_set_ids': NotRequired[list[int]],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieMapData = TypedDict('ModelMapgenieMapData', {
    'coordinateAreas': NotRequired[list[dict[str, Any]]],
    'distanceToolConfig': NotRequired[dict[str, Any]],
    'heatmapCategories': NotRequired[list[dict[str, Any]]],
    'heatmapGroups': NotRequired[list[dict[str, Any]]],
    'images': NotRequired[dict[str, Any]],
    'locations': NotRequired[list[ModelMapgenieLocation]],
    'map': NotRequired[ModelMapgenieMapRef],
    'maps': NotRequired[list[ModelMapgenieMapRef]],
    'presets': NotRequired[list[dict[str, Any]]],
    'proCategoryLocationCounts': NotRequired[dict[str, Any]],
    'regions': NotRequired[list[dict[str, Any]]],
    'routeStyles': NotRequired[list[dict[str, Any]]],
    'routes': NotRequired[list[dict[str, Any]]],
    'styles': NotRequired[dict[str, Any]],
    'tags': NotRequired[list[ModelMapgenieTag]],
    'tagsById': NotRequired[dict[str, Any]],
}, total=False)

ModelMapgenieTag = TypedDict('ModelMapgenieTag', {
    'color': NotRequired[str],
    'game_id': NotRequired[int],
    'icon': NotRequired[str],
    'icon_color': NotRequired[str],
    'id': NotRequired[int],
    'order': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieMapRef = TypedDict('ModelMapgenieMapRef', {
    'id': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieLocation = TypedDict('ModelMapgenieLocation', {
    'category_id': NotRequired[int],
    'description': NotRequired[str],
    'features': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'ign_page_id': NotRequired[dict[str, Any]],
    'latitude': NotRequired[str],
    'longitude': NotRequired[str],
    'map_id': NotRequired[int],
    'media': NotRequired[list[dict[str, Any]]],
    'region_id': NotRequired[int],
    'tags': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieHomepage = TypedDict('ModelMapgenieHomepage', {
    'default_sort': NotRequired[str],
    'description': NotRequired[str],
    'games': NotRequired[list[ModelMapgenieHomepageGame]],
    'platform_filters': NotRequired[list[str]],
    'search_input': NotRequired[str],
    'series': NotRequired[list[ModelMapgenieHomepageSeries]],
    'sort_options': NotRequired[list[ModelMapgenieHomepageOption]],
    'title': NotRequired[str],
    'upcoming_games': NotRequired[list[ModelMapgenieUpcomingGame]],
}, total=False)

ModelMapgenieUpcomingGame = TypedDict('ModelMapgenieUpcomingGame', {
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieHomepageOption = TypedDict('ModelMapgenieHomepageOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelMapgenieHomepageSeries = TypedDict('ModelMapgenieHomepageSeries', {
    'background_url': NotRequired[str],
    'game_ids': NotRequired[list[int]],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieHomepageGame = TypedDict('ModelMapgenieHomepageGame', {
    'featured_order': NotRequired[int],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'release_date': NotRequired[int],
    'search_content': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMapgenieMapPage = TypedDict('ModelMapgenieMapPage', {
    'game': NotRequired[dict[str, Any]],
    'map_data': NotRequired[dict[str, Any]],
}, total=False)

ModelMapgenieGamePage = TypedDict('ModelMapgenieGamePage', {
    'catalog': NotRequired[dict[str, Any]],
    'content_html': NotRequired[str],
    'description': NotRequired[str],
    'game': NotRequired[dict[str, Any]],
    'links': NotRequired[list[ModelMapgeniePageLink]],
    'title': NotRequired[str],
}, total=False)

ModelMapgeniePageLink = TypedDict('ModelMapgeniePageLink', {
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMapgenieGame = TypedDict('ModelMapgenieGame', {
    'available_on_ign': NotRequired[bool],
    'config': NotRequired[ModelMapgenieGameConfig],
    'domain': NotRequired[str],
    'id': NotRequired[int],
    'maps': NotRequired[list[ModelMapgenieGameMap]],
    'meta_description': NotRequired[str],
    'meta_title': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMapgenieGameMap = TypedDict('ModelMapgenieGameMap', {
    'available': NotRequired[bool],
    'game_id': NotRequired[int],
    'id': NotRequired[int],
    'premium': NotRequired[bool],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'work_in_progress': NotRequired[bool],
}, total=False)

ModelMapgenieGameConfig = TypedDict('ModelMapgenieGameConfig', {
    'heatmaps_enabled': NotRequired[bool],
    'pro_features_enabled': NotRequired[bool],
    'show_tags': NotRequired[bool],
}, total=False)

MapgenieGamesResponse = list[ModelMapgenieGame]
MapgenieGamesParams = TypedDict('MapgenieGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MapgenieGameResponse = ModelMapgenieGamePage
MapgenieGameParams = TypedDict('MapgenieGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_slug': Required[str],
}, total=False)

MapgenieMapPageResponse = ModelMapgenieMapPage
MapgenieMapPageParams = TypedDict('MapgenieMapPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_slug': Required[str],
    'map_slug': Required[str],
}, total=False)

MapgenieHomepageResponse = ModelMapgenieHomepage
MapgenieHomepageParams = TypedDict('MapgenieHomepageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MapgenieMapDataResponse = ModelMapgenieMapData
MapgenieMapDataParams = TypedDict('MapgenieMapDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'map_id': Required[int],
}, total=False)

MapgenieMapHeatmapsResponse = ModelMapgenieHeatmapsResponse
MapgenieMapHeatmapsParams = TypedDict('MapgenieMapHeatmapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'map_id': Required[int],
}, total=False)

MapgenieMapSearchResponse = ModelMapgenieSearchResponse
MapgenieMapSearchParams = TypedDict('MapgenieMapSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'map_id': Required[int],
    'query': Required[str],
}, total=False)

MapgenieChecklistResponse = ModelMapgeniePage
MapgenieChecklistParams = TypedDict('MapgenieChecklistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_slug': Required[str],
    'content_type': Required[Literal['checklist']],
}, total=False)

MapgeniePageResponse = ModelMapgeniePage
MapgeniePageParams = TypedDict('MapgeniePageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_slug': Required[str],
    'content_type': Required[Literal['guides', 'intels', 'side-quests', 'main-quests', 'intel-chains', 'companion-quests', 'expert-intels', 'key-part-intels', 'faction-quests', 'checklists', 'tools']],
    'slug': Required[str],
}, total=False)

MapgenieSitemapResponse = ModelMapgenieSitemap
MapgenieSitemapParams = TypedDict('MapgenieSitemapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class MapgenieGroup:
    @overload
    def games(self, **params: Unpack[MapgenieGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[MapgenieGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[MapgenieGamesDefaultParams]) -> MapgenieGamesResponse: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameDefaultParams]) -> MapgenieGameResponse: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageStreamParams]) -> BinaryIO: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageTextResponseParams]) -> str: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageDefaultParams]) -> MapgenieMapPageResponse: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageStreamParams]) -> BinaryIO: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageTextResponseParams]) -> str: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageDefaultParams]) -> MapgenieHomepageResponse: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataStreamParams]) -> BinaryIO: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataTextResponseParams]) -> str: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataDefaultParams]) -> MapgenieMapDataResponse: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsStreamParams]) -> BinaryIO: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsTextResponseParams]) -> str: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsDefaultParams]) -> MapgenieMapHeatmapsResponse: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchStreamParams]) -> BinaryIO: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchTextResponseParams]) -> str: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchDefaultParams]) -> MapgenieMapSearchResponse: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistTextResponseParams]) -> str: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistDefaultParams]) -> MapgenieChecklistResponse: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageDefaultParams]) -> MapgeniePageResponse: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapDefaultParams]) -> MapgenieSitemapResponse: ...

OperationId = Literal[
    'mapgenie-games',
    'mapgenie-game',
    'mapgenie-map-page',
    'mapgenie-homepage',
    'mapgenie-map-data',
    'mapgenie-map-heatmaps',
    'mapgenie-map-search',
    'mapgenie-checklist',
    'mapgenie-page',
    'mapgenie-sitemap',
]

class CrawloraClient:
    mapgenie: MapgenieGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-games'],
        params: MapgenieGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-game'],
        params: MapgenieGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-map-page'],
        params: MapgenieMapPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-homepage'],
        params: MapgenieHomepageParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieHomepageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-map-data'],
        params: MapgenieMapDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-map-heatmaps'],
        params: MapgenieMapHeatmapsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapHeatmapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-map-search'],
        params: MapgenieMapSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-checklist'],
        params: MapgenieChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieChecklistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-page'],
        params: MapgeniePageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgeniePageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mapgenie-sitemap'],
        params: MapgenieSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieSitemapResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-games'],
        params: MapgenieGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-game'],
        params: MapgenieGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-map-page'],
        params: MapgenieMapPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-homepage'],
        params: MapgenieHomepageParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieHomepageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-map-data'],
        params: MapgenieMapDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-map-heatmaps'],
        params: MapgenieMapHeatmapsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapHeatmapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-map-search'],
        params: MapgenieMapSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieMapSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-checklist'],
        params: MapgenieChecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieChecklistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-page'],
        params: MapgeniePageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgeniePageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mapgenie-sitemap'],
        params: MapgenieSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MapgenieSitemapResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MapGenieClient(CrawloraClient):
    def __enter__(self) -> MapGenieClient: ...
    @overload
    def games(self, **params: Unpack[MapgenieGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[MapgenieGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[MapgenieGamesDefaultParams]) -> MapgenieGamesResponse: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MapgenieGameDefaultParams]) -> MapgenieGameResponse: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageStreamParams]) -> BinaryIO: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageTextResponseParams]) -> str: ...
    @overload
    def map_page(self, **params: Unpack[MapgenieMapPageDefaultParams]) -> MapgenieMapPageResponse: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageStreamParams]) -> BinaryIO: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageTextResponseParams]) -> str: ...
    @overload
    def homepage(self, **params: Unpack[MapgenieHomepageDefaultParams]) -> MapgenieHomepageResponse: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataStreamParams]) -> BinaryIO: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataTextResponseParams]) -> str: ...
    @overload
    def map_data(self, **params: Unpack[MapgenieMapDataDefaultParams]) -> MapgenieMapDataResponse: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsStreamParams]) -> BinaryIO: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsTextResponseParams]) -> str: ...
    @overload
    def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsDefaultParams]) -> MapgenieMapHeatmapsResponse: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchStreamParams]) -> BinaryIO: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchTextResponseParams]) -> str: ...
    @overload
    def map_search(self, **params: Unpack[MapgenieMapSearchDefaultParams]) -> MapgenieMapSearchResponse: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistStreamParams]) -> BinaryIO: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistTextResponseParams]) -> str: ...
    @overload
    def checklist(self, **params: Unpack[MapgenieChecklistDefaultParams]) -> MapgenieChecklistResponse: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[MapgeniePageDefaultParams]) -> MapgeniePageResponse: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[MapgenieSitemapDefaultParams]) -> MapgenieSitemapResponse: ...

class AsyncMapGenieClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMapGenieClient: ...
    mapgenie: _AsyncMapgenieGroup
    @overload
    async def games(self, **params: Unpack[MapgenieGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[MapgenieGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[MapgenieGamesDefaultParams]) -> MapgenieGamesResponse: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameDefaultParams]) -> MapgenieGameResponse: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageStreamParams]) -> BinaryIO: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageTextResponseParams]) -> str: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageDefaultParams]) -> MapgenieMapPageResponse: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageStreamParams]) -> BinaryIO: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageTextResponseParams]) -> str: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageDefaultParams]) -> MapgenieHomepageResponse: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataStreamParams]) -> BinaryIO: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataTextResponseParams]) -> str: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataDefaultParams]) -> MapgenieMapDataResponse: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsStreamParams]) -> BinaryIO: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsTextResponseParams]) -> str: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsDefaultParams]) -> MapgenieMapHeatmapsResponse: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchTextResponseParams]) -> str: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchDefaultParams]) -> MapgenieMapSearchResponse: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistTextResponseParams]) -> str: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistDefaultParams]) -> MapgenieChecklistResponse: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageDefaultParams]) -> MapgeniePageResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapDefaultParams]) -> MapgenieSitemapResponse: ...

class _AsyncMapgenieGroup:
    @overload
    async def games(self, **params: Unpack[MapgenieGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[MapgenieGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[MapgenieGamesDefaultParams]) -> MapgenieGamesResponse: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MapgenieGameDefaultParams]) -> MapgenieGameResponse: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageStreamParams]) -> BinaryIO: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageTextResponseParams]) -> str: ...
    @overload
    async def map_page(self, **params: Unpack[MapgenieMapPageDefaultParams]) -> MapgenieMapPageResponse: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageStreamParams]) -> BinaryIO: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageTextResponseParams]) -> str: ...
    @overload
    async def homepage(self, **params: Unpack[MapgenieHomepageDefaultParams]) -> MapgenieHomepageResponse: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataStreamParams]) -> BinaryIO: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataTextResponseParams]) -> str: ...
    @overload
    async def map_data(self, **params: Unpack[MapgenieMapDataDefaultParams]) -> MapgenieMapDataResponse: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsStreamParams]) -> BinaryIO: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsTextResponseParams]) -> str: ...
    @overload
    async def map_heatmaps(self, **params: Unpack[MapgenieMapHeatmapsDefaultParams]) -> MapgenieMapHeatmapsResponse: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchTextResponseParams]) -> str: ...
    @overload
    async def map_search(self, **params: Unpack[MapgenieMapSearchDefaultParams]) -> MapgenieMapSearchResponse: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistTextResponseParams]) -> str: ...
    @overload
    async def checklist(self, **params: Unpack[MapgenieChecklistDefaultParams]) -> MapgenieChecklistResponse: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[MapgeniePageDefaultParams]) -> MapgeniePageResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[MapgenieSitemapDefaultParams]) -> MapgenieSitemapResponse: ...

MapgenieGamesDefaultParams = TypedDict('MapgenieGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MapgenieGamesTextResponseParams = TypedDict('MapgenieGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MapgenieGamesStreamParams = TypedDict('MapgenieGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MapgenieGameDefaultParams = TypedDict('MapgenieGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_slug': Required[str],
}, total=False)

MapgenieGameTextResponseParams = TypedDict('MapgenieGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_slug': Required[str],
}, total=False)

MapgenieGameStreamParams = TypedDict('MapgenieGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_slug': Required[str],
}, total=False)

MapgenieMapPageDefaultParams = TypedDict('MapgenieMapPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_slug': Required[str],
    'map_slug': Required[str],
}, total=False)

MapgenieMapPageTextResponseParams = TypedDict('MapgenieMapPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_slug': Required[str],
    'map_slug': Required[str],
}, total=False)

MapgenieMapPageStreamParams = TypedDict('MapgenieMapPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_slug': Required[str],
    'map_slug': Required[str],
}, total=False)

MapgenieHomepageDefaultParams = TypedDict('MapgenieHomepageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MapgenieHomepageTextResponseParams = TypedDict('MapgenieHomepageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MapgenieHomepageStreamParams = TypedDict('MapgenieHomepageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MapgenieMapDataDefaultParams = TypedDict('MapgenieMapDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapDataTextResponseParams = TypedDict('MapgenieMapDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapDataStreamParams = TypedDict('MapgenieMapDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapHeatmapsDefaultParams = TypedDict('MapgenieMapHeatmapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapHeatmapsTextResponseParams = TypedDict('MapgenieMapHeatmapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapHeatmapsStreamParams = TypedDict('MapgenieMapHeatmapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'map_id': Required[int],
}, total=False)

MapgenieMapSearchDefaultParams = TypedDict('MapgenieMapSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'map_id': Required[int],
    'query': Required[str],
}, total=False)

MapgenieMapSearchTextResponseParams = TypedDict('MapgenieMapSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'map_id': Required[int],
    'query': Required[str],
}, total=False)

MapgenieMapSearchStreamParams = TypedDict('MapgenieMapSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'map_id': Required[int],
    'query': Required[str],
}, total=False)

MapgenieChecklistDefaultParams = TypedDict('MapgenieChecklistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['checklist']],
}, total=False)

MapgenieChecklistTextResponseParams = TypedDict('MapgenieChecklistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['checklist']],
}, total=False)

MapgenieChecklistStreamParams = TypedDict('MapgenieChecklistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['checklist']],
}, total=False)

MapgeniePageDefaultParams = TypedDict('MapgeniePageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['guides', 'intels', 'side-quests', 'main-quests', 'intel-chains', 'companion-quests', 'expert-intels', 'key-part-intels', 'faction-quests', 'checklists', 'tools']],
    'slug': Required[str],
}, total=False)

MapgeniePageTextResponseParams = TypedDict('MapgeniePageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['guides', 'intels', 'side-quests', 'main-quests', 'intel-chains', 'companion-quests', 'expert-intels', 'key-part-intels', 'faction-quests', 'checklists', 'tools']],
    'slug': Required[str],
}, total=False)

MapgeniePageStreamParams = TypedDict('MapgeniePageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_slug': Required[str],
    'content_type': Required[Literal['guides', 'intels', 'side-quests', 'main-quests', 'intel-chains', 'companion-quests', 'expert-intels', 'key-part-intels', 'faction-quests', 'checklists', 'tools']],
    'slug': Required[str],
}, total=False)

MapgenieSitemapDefaultParams = TypedDict('MapgenieSitemapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MapgenieSitemapTextResponseParams = TypedDict('MapgenieSitemapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MapgenieSitemapStreamParams = TypedDict('MapgenieSitemapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
