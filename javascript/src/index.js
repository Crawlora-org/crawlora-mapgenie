import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MapGenieClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mapgenie-js/0.1.0" });
    this["games"] = (...args) => this.request("mapgenie-games", ...args);
    this["game"] = (...args) => this.request("mapgenie-game", ...args);
    this["mapPage"] = (...args) => this.request("mapgenie-map-page", ...args);
    this["homepage"] = (...args) => this.request("mapgenie-homepage", ...args);
    this["mapData"] = (...args) => this.request("mapgenie-map-data", ...args);
    this["mapHeatmaps"] = (...args) => this.request("mapgenie-map-heatmaps", ...args);
    this["mapSearch"] = (...args) => this.request("mapgenie-map-search", ...args);
    this["checklist"] = (...args) => this.request("mapgenie-checklist", ...args);
    this["page"] = (...args) => this.request("mapgenie-page", ...args);
    this["sitemap"] = (...args) => this.request("mapgenie-sitemap", ...args);
  }
}

export { MapGenieClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MapGenieClient;
