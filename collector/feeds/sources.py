import json
from pathlib import Path

def load_sources():
    with open(Path(__file__).parent / 'sources.json', encoding='UTF-8') as file:
        return json.load(file)