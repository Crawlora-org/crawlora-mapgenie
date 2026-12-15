import os

from crawlora_mapgenie import MapGenieClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MapGenieClient(api_key=api_key) as client:
    homepage = client.homepage()
    print('homepage', homepage)
    game = client.game(game_slug='elden-ring')
    print('game', game)
