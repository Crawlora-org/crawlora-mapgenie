# Crawlora Map Genie API client for Java

The official Java client for Crawlora's hosted Map Genie API. It exposes 10 endpoints covering game and map discovery, map data and heatmaps, location search, and checklists. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-mapgenie</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-console) to get an API key.

```java
import net.crawlora.mapgenie.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.homepage(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Map Genie API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-mapgenie)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-java-api-docs)
