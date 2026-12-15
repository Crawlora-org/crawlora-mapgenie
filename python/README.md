# crawlora-mapgenie — Map Genie API client for Python

Python client for Crawlora's hosted Map Genie API. It exposes 10 API endpoints covering game and map discovery, map data and heatmaps, location search, and checklists. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-homepage); the package does not run a browser or scrape
Map Genie locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Map Genie or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-pricing)

## Install

```sh
python -m pip install crawlora-mapgenie
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_mapgenie import MapGenieClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MapGenieClient(api_key=api_key) as client:
    result_1 = client.homepage()
    print(result_1)
    result_2 = client.game(game_slug='elden-ring')
    print(result_2)
```

The package also exports `Client` as an alias for `MapGenieClient`. Operation
methods are available directly in snake_case and through the `mapgenie`
group. The async package client is `AsyncMapGenieClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_mapgenie import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.homepage()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/examples/python.py) for a complete usage example.

## Supported Map Genie API endpoints

This package exposes every route below through direct snake_case methods and the `mapgenie` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
