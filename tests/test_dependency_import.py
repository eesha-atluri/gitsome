def test_feedparser_dependency_version():
    import feedparser
    major_version = int(feedparser.__version__.split(".")[0])
    assert major_version >= 6