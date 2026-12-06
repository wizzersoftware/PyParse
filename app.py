from flask import Flask, render_template
import feedparser

app = Flask(__name__)

@app.route('/')
def index():
    rss_feed = feedparser.parse('https://feeds.bbci.co.uk/portuguese/rss.xml')
    return render_template('index.html', rss_feed=rss_feed)

if __name__ == '__main__':
    app.run(debug=True)