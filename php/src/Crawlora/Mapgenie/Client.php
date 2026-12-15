<?php

declare(strict_types=1);

namespace Crawlora\Mapgenie;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'mapgenie';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["mapgenie-checklist", "mapgenie-game", "mapgenie-games", "mapgenie-homepage", "mapgenie-map-data", "mapgenie-map-heatmaps", "mapgenie-map-page", "mapgenie-map-search", "mapgenie-page", "mapgenie-sitemap"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"mapgenie-checklist": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-checklist", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map Genie checklist route", "enum": ["checklist"], "in": "path", "name": "content_type", "required": true, "type": "string"}], "path": "/mapgenie/pages/{game_slug}/{content_type}", "pathParams": ["game_slug", "content_type"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-game": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-game", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}], "path": "/mapgenie/games/{game_slug}", "pathParams": ["game_slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-games": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-games", "method": "GET", "params": [], "path": "/mapgenie/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-homepage": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-homepage", "method": "GET", "params": [], "path": "/mapgenie/homepage", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-data": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-data", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 115}], "path": "/mapgenie/maps/{map_id}/data", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-heatmaps": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-heatmaps", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 1}], "path": "/mapgenie/maps/{map_id}/heatmaps", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-page": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-page", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map slug from the selected game's maps", "in": "path", "name": "map_slug", "required": true, "type": "string", "x-example": "night-city"}], "path": "/mapgenie/games/{game_slug}/maps/{map_slug}", "pathParams": ["game_slug", "map_slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-search": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-search", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 115}, {"description": "Map Genie free-text search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "fast%20travel"}], "path": "/mapgenie/maps/{map_id}/search", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mapgenie-page": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-page", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map Genie page type", "enum": ["guides", "intels", "side-quests", "main-quests", "intel-chains", "companion-quests", "expert-intels", "key-part-intels", "faction-quests", "checklists", "tools"], "in": "path", "name": "content_type", "required": true, "type": "string"}, {"description": "Page slug from the Map Genie sitemap or game page links", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "iconic-weapons"}], "path": "/mapgenie/pages/{game_slug}/{content_type}/{slug}", "pathParams": ["game_slug", "content_type", "slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-sitemap", "method": "GET", "params": [], "path": "/mapgenie/sitemap", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-mapgenie-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-games", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-game", $params, $responseType);
    }
    public function map_page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-map-page", $params, $responseType);
    }
    public function homepage(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-homepage", $params, $responseType);
    }
    public function map_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-map-data", $params, $responseType);
    }
    public function map_heatmaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-map-heatmaps", $params, $responseType);
    }
    public function map_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-map-search", $params, $responseType);
    }
    public function checklist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-checklist", $params, $responseType);
    }
    public function page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-page", $params, $responseType);
    }
    public function sitemap(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mapgenie-sitemap", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
