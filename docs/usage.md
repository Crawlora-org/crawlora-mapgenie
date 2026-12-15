# Map Genie API endpoint reference and client usage

This reference lists all 10 public Map Genie API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/mapgenie`, `crawlora-mapgenie`, and `crawlora-mapgenie` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Map Genie locally; Crawlora is independent from and not endorsed by Map Genie or its owners.

The package tracks the public API contract revision `sha256:a0052a625705e5f8388b3039f22e958c43492cfe90e5ca24d21da230dc235711` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `mapgenie`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `checklist` | `checklist` | `mapgenie.checklist` | `GET /mapgenie/pages/{game_slug}/{content_type}` | `game_slug` (path, required), `content_type` (path, required; values: `checklist`) | Read a public Map Genie checklist page |
| `game` | `game` | `mapgenie.game` | `GET /mapgenie/games/{game_slug}` | `game_slug` (path, required) | Discover a Map Genie game's maps and guide links |
| `games` | `games` | `mapgenie.games` | `GET /mapgenie/games` | — | List Map Genie's public games and map catalog |
| `homepage` | `homepage` | `mapgenie.homepage` | `GET /mapgenie/homepage` | — | Discover Map Genie's homepage games and ordering |
| `mapData` | `map_data` | `mapgenie.map_data` | `GET /mapgenie/maps/{map_id}/data` | `map_id` (path, required) | Read a map's public POIs, regions, tags and counts |
| `mapHeatmaps` | `map_heatmaps` | `mapgenie.map_heatmaps` | `GET /mapgenie/maps/{map_id}/heatmaps` | `map_id` (path, required) | List a map's public heatmap categories |
| `mapPage` | `map_page` | `mapgenie.map_page` | `GET /mapgenie/games/{game_slug}/maps/{map_slug}` | `game_slug` (path, required), `map_slug` (path, required) | Read a public map's categories and map configuration |
| `mapSearch` | `map_search` | `mapgenie.map_search` | `GET /mapgenie/maps/{map_id}/search` | `map_id` (path, required), `query` (query, required) | Search locations on one Map Genie map |
| `page` | `page` | `mapgenie.page` | `GET /mapgenie/pages/{game_slug}/{content_type}/{slug}` | `game_slug` (path, required), `content_type` (path, required; values: `guides`, `intels`, `side-quests`, `main-quests`, `intel-chains`, `companion-quests`, `expert-intels`, `key-part-intels`, `faction-quests`, `checklists`, `tools`), `slug` (path, required) | Read one public Map Genie resource or tools page |
| `sitemap` | `sitemap` | `mapgenie.sitemap` | `GET /mapgenie/sitemap` | — | Discover Map Genie games, maps, guides and other public pages |

## Client forms

- JavaScript: import `MapGenieClient` (also exported as `Client`) from `@crawlora-org/mapgenie`; use `new MapGenieClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MapGenieClient` (also exported as `Client`) from `crawlora_mapgenie`; use `with MapGenieClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMapGenieClient`, used with `async with` and `await`.
- Rust: add `crawlora-mapgenie` with Cargo; import `Client` and the generated operation parameter struct, then call `client.mapgenie.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
