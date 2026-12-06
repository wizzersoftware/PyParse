from feed_to_sqlite import ingest_feed
from feeds.sources import load_sources

FEEDS = load_sources()

for feed in FEEDS:
    if feed['enabled']:
        ingest_feed(
            'data/pyparse.db',
            url=feed['url'],
            table_name='articles'
        )