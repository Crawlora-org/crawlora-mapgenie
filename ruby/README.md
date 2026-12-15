# Crawlora Map Genie API client for Ruby (`crawlora-mapgenie`)

This Ruby gem calls Crawlora's hosted Map Genie API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering game and map discovery, map data and heatmaps, location search, and checklists; it does not call or scrape Map Genie directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-pricing)

## Install

```ruby
gem "crawlora-mapgenie"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/mapgenie"

client = Crawlora::Mapgenie::Client.new
result = client.request("mapgenie-homepage", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Mapgenie::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Map Genie API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-mapgenie) for account setup, the API operation reference, and release history.
