# @crawlora-org/mapgenie — Map Genie API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Map Genie API.
It exposes 10 API endpoints for game and map discovery, map data and heatmaps, location search, and checklists through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-homepage). It does not run a browser or scrape Map Genie locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Map Genie or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-pricing)

## Install

```sh
npm install @crawlora-org/mapgenie
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MapGenieClient } from "@crawlora-org/mapgenie";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MapGenieClient({ apiKey });
const result1 = await client.homepage({});
console.log(result1);
const result2 = await client.game({ game_slug: "elden-ring" });
console.log(result2);
```

The client also exports `Client` as an alias for `MapGenieClient`. Operation
methods are available directly in camelCase and through the `mapgenie`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Map Genie API endpoints

This package exposes each route below as a direct method and through the `mapgenie` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
