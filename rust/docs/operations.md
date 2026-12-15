# Crawlora Map Genie Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mapgenie | `mapgenie.games` | `mapgenie-games` | `GET /mapgenie/games` | none | `ApiKeyAuth` | `MapgenieGamesResponse` |  |
| mapgenie | `mapgenie.game` | `mapgenie-game` | `GET /mapgenie/games/{game_slug}` | `game_slug` (path String required) | `ApiKeyAuth` | `MapgenieGameResponse` |  |
| mapgenie | `mapgenie.map_page` | `mapgenie-map-page` | `GET /mapgenie/games/{game_slug}/maps/{map_slug}` | `game_slug` (path String required)<br>`map_slug` (path String required) | `ApiKeyAuth` | `MapgenieMapPageResponse` |  |
| mapgenie | `mapgenie.homepage` | `mapgenie-homepage` | `GET /mapgenie/homepage` | none | `ApiKeyAuth` | `MapgenieHomepageResponse` |  |
| mapgenie | `mapgenie.map_data` | `mapgenie-map-data` | `GET /mapgenie/maps/{map_id}/data` | `map_id` (path i64 required) | `ApiKeyAuth` | `MapgenieMapDataResponse` |  |
| mapgenie | `mapgenie.map_heatmaps` | `mapgenie-map-heatmaps` | `GET /mapgenie/maps/{map_id}/heatmaps` | `map_id` (path i64 required) | `ApiKeyAuth` | `MapgenieMapHeatmapsResponse` |  |
| mapgenie | `mapgenie.map_search` | `mapgenie-map-search` | `GET /mapgenie/maps/{map_id}/search` | `map_id` (path i64 required)<br>`query` (query String required) | `ApiKeyAuth` | `MapgenieMapSearchResponse` |  |
| mapgenie | `mapgenie.checklist` | `mapgenie-checklist` | `GET /mapgenie/pages/{game_slug}/{content_type}` | `game_slug` (path String required)<br>`content_type` (path String enum{checklist} required) | `ApiKeyAuth` | `MapgenieChecklistResponse` |  |
| mapgenie | `mapgenie.page` | `mapgenie-page` | `GET /mapgenie/pages/{game_slug}/{content_type}/{slug}` | `game_slug` (path String required)<br>`content_type` (path String enum{guides, intels, side-quests, main-quests, intel-chains, companion-quests, expert-intels, key-part-intels, faction-quests, checklists, tools} required)<br>`slug` (path String required) | `ApiKeyAuth` | `MapgeniePageResponse` |  |
| mapgenie | `mapgenie.sitemap` | `mapgenie-sitemap` | `GET /mapgenie/sitemap` | none | `ApiKeyAuth` | `MapgenieSitemapResponse` |  |
