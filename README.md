# Map Genie clients for Crawlora

Official Crawlora client packages for the hosted Map Genie API. Access 10 API endpoints covering game and map discovery, map data and heatmaps, location search, and checklists from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Map Genie locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Map Genie or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/mapgenie`](javascript/README.md)
- Python: [`crawlora-mapgenie`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-mapgenie`](go.mod)
- Ruby: [`crawlora-mapgenie`](ruby/README.md)
- Java: [`net.crawlora:crawlora-mapgenie:0.1.0`](java/README.md)
- PHP: [`crawlora/mapgenie`](php/README.md)
- Rust: [`crawlora-mapgenie`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Map Genie API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mapgenie/games` | `mapgenie-games` | List Map Genie's public games and map catalog |
| `GET` | `/mapgenie/games/{game_slug}` | `mapgenie-game` | Discover a Map Genie game's maps and guide links |
| `GET` | `/mapgenie/games/{game_slug}/maps/{map_slug}` | `mapgenie-map-page` | Read a public map's categories and map configuration |
| `GET` | `/mapgenie/homepage` | `mapgenie-homepage` | Discover Map Genie's homepage games and ordering |
| `GET` | `/mapgenie/maps/{map_id}/data` | `mapgenie-map-data` | Read a map's public POIs, regions, tags and counts |
| `GET` | `/mapgenie/maps/{map_id}/heatmaps` | `mapgenie-map-heatmaps` | List a map's public heatmap categories |
| `GET` | `/mapgenie/maps/{map_id}/search` | `mapgenie-map-search` | Search locations on one Map Genie map |
| `GET` | `/mapgenie/pages/{game_slug}/{content_type}` | `mapgenie-checklist` | Read a public Map Genie checklist page |
| `GET` | `/mapgenie/pages/{game_slug}/{content_type}/{slug}` | `mapgenie-page` | Read one public Map Genie resource or tools page |
| `GET` | `/mapgenie/sitemap` | `mapgenie-sitemap` | Discover Map Genie games, maps, guides and other public pages |

## License

MIT. See [LICENSE](LICENSE).
