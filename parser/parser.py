import feedparser

bbc_data = feedparser.parse('https://feeds.bbci.co.uk/portuguese/rss.xml')

for post in bbc_data['entries']:
    print(post['link'])
    print(post['title'])