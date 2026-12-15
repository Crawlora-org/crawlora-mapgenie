import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MapGenieClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  games(params?: OperationParamsMap["mapgenie-games"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["mapgenie-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mapPage(params: OperationParamsMap["mapgenie-map-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  homepage(params?: OperationParamsMap["mapgenie-homepage"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mapData(params: OperationParamsMap["mapgenie-map-data"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mapHeatmaps(params: OperationParamsMap["mapgenie-map-heatmaps"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mapSearch(params: OperationParamsMap["mapgenie-map-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  checklist(params: OperationParamsMap["mapgenie-checklist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  page(params: OperationParamsMap["mapgenie-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemap(params?: OperationParamsMap["mapgenie-sitemap"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  games(params?: OperationParamsMap["mapgenie-games"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["mapgenie-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mapPage(params: OperationParamsMap["mapgenie-map-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  homepage(params?: OperationParamsMap["mapgenie-homepage"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mapData(params: OperationParamsMap["mapgenie-map-data"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mapHeatmaps(params: OperationParamsMap["mapgenie-map-heatmaps"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mapSearch(params: OperationParamsMap["mapgenie-map-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  checklist(params: OperationParamsMap["mapgenie-checklist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  page(params: OperationParamsMap["mapgenie-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemap(params?: OperationParamsMap["mapgenie-sitemap"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  games(...args: OperationRequestArgs<"mapgenie-games">): Promise<OperationResponseMap["mapgenie-games"]>;
  game(...args: OperationRequestArgs<"mapgenie-game">): Promise<OperationResponseMap["mapgenie-game"]>;
  mapPage(...args: OperationRequestArgs<"mapgenie-map-page">): Promise<OperationResponseMap["mapgenie-map-page"]>;
  homepage(...args: OperationRequestArgs<"mapgenie-homepage">): Promise<OperationResponseMap["mapgenie-homepage"]>;
  mapData(...args: OperationRequestArgs<"mapgenie-map-data">): Promise<OperationResponseMap["mapgenie-map-data"]>;
  mapHeatmaps(...args: OperationRequestArgs<"mapgenie-map-heatmaps">): Promise<OperationResponseMap["mapgenie-map-heatmaps"]>;
  mapSearch(...args: OperationRequestArgs<"mapgenie-map-search">): Promise<OperationResponseMap["mapgenie-map-search"]>;
  checklist(...args: OperationRequestArgs<"mapgenie-checklist">): Promise<OperationResponseMap["mapgenie-checklist"]>;
  page(...args: OperationRequestArgs<"mapgenie-page">): Promise<OperationResponseMap["mapgenie-page"]>;
  sitemap(...args: OperationRequestArgs<"mapgenie-sitemap">): Promise<OperationResponseMap["mapgenie-sitemap"]>;
}
export { MapGenieClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MapGenieClient;
