import { MapGenieClient } from "../src/index.js";

const client = new MapGenieClient({ apiKey: "test-key" });
void client.game({"game_slug": "sample"});
void client.request("mapgenie-game", {"game_slug": "sample"});
const streamResponse: Promise<Response> = client.request("mapgenie-game", {"game_slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mapgenie-game", {"game_slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.game({"game_slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mapgenie-game", {"game_slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("mapgenie-game", {"game_slug": "sample"}, { responseType: "text" });
void rawText;


void client.games();
void client.request("mapgenie-games");
// @ts-expect-error The selected operation requires its documented params.
void client.game();
