def test_feedparser_dependency_version():
    import feedparser
    major_version = int(feedparser.__version__.split(".")[0])
    assert major_version >= 6


def test_feedparser_can_parse_basic_feed():
    import feedparser

    sample_feed = """<?xml version="1.0"?>
    <rss version="2.0">
      <channel>
        <title>Test Feed</title>
        <item>
          <title>Test Item</title>
          <link>https://example.com</link>
        </item>
      </channel>
    </rss>
    """

    parsed = feedparser.parse(sample_feed)
    assert parsed.feed.title == "Test Feed"
    assert parsed.entries[0].title == "Test Item"