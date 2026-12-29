import unittest
from html.parser import HTMLParser
from pathlib import Path

HOME_PAGE = Path(__file__).resolve().parent.parent / "index.html"
VOID_TAGS = {"br", "hr", "img", "input", "link", "meta"}


class HomePageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open_tags = []
        self.elements = []
        self.texts = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag not in VOID_TAGS:
            self.open_tags.append(tag)

    def handle_endtag(self, tag):
        if self.open_tags and self.open_tags[-1] == tag:
            self.open_tags.pop()

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.texts.append((tuple(self.open_tags), text))


class HomePageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = HomePageParser()
        cls.page.feed(HOME_PAGE.read_text(encoding="utf-8"))
        cls.page.close()

    def text_at(self, *path):
        return [text for tags, text in self.page.texts if tags == path]

    def test_heading_greets_the_visitor(self):
        self.assertEqual(
            self.text_at("html", "body", "main", "h1"), ["Hello, welcome!"]
        )

    def test_message_follows_the_greeting(self):
        body_texts = [
            text for tags, text in self.page.texts if tags[:2] == ("html", "body")
        ]
        self.assertEqual(body_texts, ["Hello, welcome!", "We're glad you're here."])
        self.assertEqual(
            self.text_at("html", "body", "main", "p"), ["We're glad you're here."]
        )

    def test_page_title(self):
        self.assertEqual(self.text_at("html", "head", "title"), ["Welcome"])

    def test_language_and_mobile_viewport(self):
        self.assertIn(("html", {"lang": "en"}), self.page.elements)
        self.assertIn(
            (
                "meta",
                {"name": "viewport", "content": "width=device-width, initial-scale=1"},
            ),
            self.page.elements,
        )


if __name__ == "__main__":
    unittest.main()
