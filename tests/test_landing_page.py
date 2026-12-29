import json
import re
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

NODE_HARNESS = r"""
const fs = require("fs");
const vm = require("vm");
const make = (dataset) => ({
  dataset,
  handlers: {},
  addEventListener(type, handler) { this.handlers[type] = handler; },
});
const form = make({});
form.action = "mailto:hehehaha@example.com";
form.elements = { offer: { value: "Labelling" }, want: { value: "A sample" } };
const message = { textContent: "" };
const quote = make({ want: "A quote" });
const synthetic = make({ offer: "Synthetic data", want: "A sample" });
const document = {
  querySelector: (selector) => ({ "#ask form": form, "#request-status": message })[selector],
  querySelectorAll: () => [quote, synthetic],
};
vm.runInNewContext(fs.readFileSync(process.argv[1], "utf8"), { document });
const state = () => [form.elements.offer.value, form.elements.want.value];
const result = {};
quote.handlers.click();
result.quote = state();
synthetic.handlers.click();
result.synthetic = state();
result.before = message.textContent;
form.handlers.submit();
result.after = message.textContent;
console.log(JSON.stringify(result));
"""


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)


class LandingPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.css = (ROOT / "styles.css").read_text(encoding="utf-8")
        cls.js = (ROOT / "script.js").read_text(encoding="utf-8")
        cls.page = Page()
        cls.page.feed(cls.html)
        cls.text = " ".join("".join(cls.page.text).split())

    def attrs(self, tag):
        return [attrs for name, attrs in self.page.tags if name == tag]

    def test_both_offers_in_table_head(self):
        head = self.html.split("<thead>")[1].split("</thead>")[0]
        for expected in (
            "<h2>Labelling</h2>",
            "You have data. We mark what is in it.",
            "Get a labelled sample",
            "<h2>Synthetic data</h2>",
            "You lack data. We make new examples.",
            "Get a synthetic sample",
        ):
            self.assertIn(expected, head)

    def test_five_kinds_each_with_three_examples(self):
        rows = re.findall(r'<tr><th scope="row">.*?</tr>', self.html, re.S)
        kinds = [re.search(r'scope="row">([^<]+)<', row).group(1) for row in rows]
        self.assertEqual(kinds, ["Photos", "Text", "Audio", "Tables", "Sensor logs"])
        for row in rows:
            for name in ("rawc", "lab", "syn"):
                self.assertEqual(row.count('<td class="' + name), 1, row[:60])

    def test_links_carry_the_matching_choice(self):
        links = [a for a in self.attrs("a") if a.get("href") == "#ask"]
        self.assertEqual(
            [(a.get("data-offer"), a.get("data-want")) for a in links],
            [(None, "A quote"), ("Labelling", "A sample"), ("Synthetic data", "A sample")],
        )
        self.assertEqual([a for a in self.attrs("section") if a.get("id") == "ask"].__len__(), 1)

    def test_request_form(self):
        form = self.attrs("form")[0]
        self.assertEqual(form["action"], "mailto:hehehaha@example.com")
        self.assertEqual(form["method"], "post")
        self.assertEqual(form["enctype"], "text/plain")
        radios = [a for a in self.attrs("input") if a.get("type") == "radio"]
        self.assertEqual([a["value"] for a in radios], ["Labelling", "Synthetic data"])
        self.assertEqual(["checked" in a for a in radios], [True, False])
        email = [a for a in self.attrs("input") if a.get("name") == "email"][0]
        self.assertEqual(email["type"], "email")
        self.assertIn("required", email)
        self.assertEqual(re.findall(r"<option>([^<]+)</option>", self.html), ["A sample", "A quote"])
        status = [a for a in self.attrs("p") if a.get("id") == "request-status"]
        self.assertEqual(status[0]["role"], "status")

    def test_footer_is_honest(self):
        footer = self.html.split("<footer>")[1].split("</footer>")[0]
        self.assertIn(
            '<a href="mailto:hehehaha@example.com">hehehaha@example.com</a>',
            footer,
        )
        self.assertIn("Examples are illustrations, not customer data.", footer)
        for placeholder in ("[contact email]", "[company address]"):
            self.assertNotIn(placeholder, footer)

    def test_styles_are_linked_and_complete(self):
        self.assertIn("styles.css", [a.get("href") for a in self.attrs("link")])
        self.assertIn("script.js", [a.get("src") for a in self.attrs("script")])
        used = set(re.findall(r"var\((--[\w-]+)\)", self.css))
        defined = set(re.findall(r"(--[\w-]+)\s*:", self.css))
        self.assertTrue(used)
        self.assertEqual(used - defined, set())
        self.assertEqual(self.css.count("{"), self.css.count("}"))
        for expected in ("--lab:#ffef9f", "--syn:#bfe9df", "@media(max-width:1000px)", "@media(max-width:700px)"):
            self.assertIn(expected, self.css)

    def test_nothing_loads_from_other_sites(self):
        for source in (self.html, self.css, self.js):
            self.assertIsNone(re.search(r"https?://|@import|url\(", source))

    @unittest.skipUnless(shutil.which("node"), "Node.js is not installed")
    def test_script_behaviour(self):
        done = subprocess.run(
            ["node", "-e", NODE_HARNESS, str(ROOT / "script.js")],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(done.stdout), {
            "quote": ["Labelling", "A quote"],
            "synthetic": ["Synthetic data", "A sample"],
            "before": "",
            "after": "Your email app should open with your request in it. "
                     "Press send there to finish. "
                     "If nothing opened, write to hehehaha@example.com.",
        })


if __name__ == "__main__":
    unittest.main()
