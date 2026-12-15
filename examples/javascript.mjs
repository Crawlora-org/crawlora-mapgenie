import { MapGenieClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MapGenieClient({ apiKey });

  const homepage = await client.homepage({  });
  console.log("homepage", homepage);
  const game = await client.game({ game_slug: "elden-ring" });
  console.log("game", game);
