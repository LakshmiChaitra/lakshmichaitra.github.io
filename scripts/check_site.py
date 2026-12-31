"""Check the static portfolio's public routes, assets and generated content."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://lakshmichaitra.github.io/"
RESUME = ROOT / "Lakshmi_Chaitra_Resume.pdf"
LEGACY = ROOT / "playground/index.html"
RESEARCH = ROOT / "research/index.html"
PROJECTS = ROOT / "projects/index.html"
VIDEOS = ROOT / "videos/index.html"
STUDIES = {"hupp-lid", "quantum-decoder", "secondguess"}
APPLICATIONS = {
    "docchat", "personalearn", "retaincart", "seamless-minds", "upi-fraud",
    "midnight-castle", "stackspace", "anusha-art-academy", "fashion-queen",
}
CASES = sorted((ROOT / "projects").glob("*/index.html"))
PAGES = [ROOT / "index.html", ROOT / "about/index.html", RESEARCH, PROJECTS, *CASES]


def canonical(path):
    return BASE + path.relative_to(ROOT).as_posix().removesuffix("index.html")


def local_path(source, ref):
    url = urlsplit(ref)
    if url.scheme or url.netloc:
        return None
    if not url.path:
        return source
    target = (source.parent / unquote(url.path)).resolve()
    return target / "index.html" if target.is_dir() else target


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.lang = self.canonical = None
        self.ids, self.tags, self.refs = [], [], []
        self.assets, self.links = [], []
        self.meta = {}
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        self.tags.append(tag)
        if "id" in attr:
            self.ids.append(attr["id"])
        if tag == "html":
            self.lang = attr.get("lang")
        if tag == "meta":
            self.meta[attr.get("name") or attr.get("property") or attr.get("http-equiv")] = attr.get("content")
        if tag == "link" and attr.get("rel") == "canonical":
            self.canonical = attr["href"]
            return
        if tag == "a" and attr.get("href"):
            self.links.append(attr)
        refs = [attr[key] for key in ("href", "src", "poster") if attr.get(key)]
        for key in ("srcset", "imagesrcset"):
            refs.extend(item.split()[0] for item in attr.get(key, "").split(",") if item.strip())
        self.refs.extend(refs)
        if tag != "a":
            self.assets.extend(refs)

    def case_links(self):
        targets = {local_path(self.path, link["href"]) for link in self.links}
        return {case.parent.name for case in CASES if case in targets}


class SiteChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {path: Page(path) for path in [*PAGES, LEGACY, VIDEOS]}

    def test_all_case_routes_present(self):
        self.assertEqual(len(PAGES), 16)
        self.assertTrue((ROOT / ".nojekyll").is_file())
        self.assertTrue(LEGACY.is_file())
        self.assertEqual({p.parent.name for p in CASES}, STUDIES | APPLICATIONS)
        self.assertEqual(self.pages[RESEARCH].case_links(), STUDIES)
        self.assertEqual(self.pages[PROJECTS].case_links(), APPLICATIONS)
        sitemap = ET.parse(ROOT / "sitemap.xml")
        self.assertCountEqual(
            [entry.text for entry in sitemap.findall(".//{*}loc")],
            [canonical(path) for path in PAGES],
        )

    def test_project_videos_stay_with_their_cases(self):
        for path in CASES:
            page = self.pages[path]
            self.assertIn("video", page.ids)
            self.assertIn("video", page.tags)
            self.assertIn("track", page.tags)
        for path in PAGES:
            page = self.pages[path]
            self.assertNotIn(VIDEOS, [local_path(path, a["href"]) for a in page.links])
            self.assertNotIn("experiment-title", page.ids)
        target = "../index.html#projects"
        self.assertEqual(self.pages[VIDEOS].meta.get("refresh"), "0;url=" + target)
        self.assertIn(target, [a["href"] for a in self.pages[VIDEOS].links])

    def test_homepage_reading_order(self):
        homepage = self.pages[ROOT / "index.html"]
        anchors = ["home", "research", "projects", "education", "skills", "experience",
                   "training", "certifications", "contact"]
        order = [homepage.ids.index(anchor) for anchor in anchors]
        self.assertEqual(order, sorted(order))
        self.assertEqual(homepage.case_links(), STUDIES | APPLICATIONS)

    def test_local_files_and_fragments_resolve(self):
        for path, page in self.pages.items():
            for ref in page.refs:
                target = local_path(path, ref)
                if target is None:
                    continue
                context = f"{path.relative_to(ROOT)} → {ref}"
                self.assertTrue(target.is_relative_to(ROOT), context)
                self.assertTrue(target.is_file(), context)
                fragment = unquote(urlsplit(ref).fragment)
                if fragment and target.suffix == ".html":
                    self.assertIn(fragment, self.pages[target].ids, context)

    def test_semantics_and_metadata(self):
        for path in PAGES:
            with self.subTest(page=path.relative_to(ROOT)):
                page = self.pages[path]
                self.assertEqual(page.lang, "en")
                self.assertEqual(page.tags.count("main"), 1)
                self.assertEqual(page.tags.count("h1"), 1)
                self.assertEqual(len(page.ids), len(set(page.ids)))
                self.assertEqual(page.canonical, canonical(path))
                self.assertEqual(page.meta.get("og:url"), canonical(path))
                for key in ("description", "og:title", "og:description", "og:image"):
                    self.assertTrue(page.meta.get(key), key)
                image = page.meta["og:image"]
                self.assertTrue(image.startswith(BASE), image)
                asset = local_path(ROOT / "index.html", image.removeprefix(BASE))
                self.assertTrue(asset and asset.is_relative_to(ROOT) and asset.is_file(), image)

    def test_portfolio_resume_downloads(self):
        data = RESUME.read_bytes()
        self.assertTrue(data.startswith(b"%PDF-"))
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "fbeaa70e7d28cd1f51305bf71b80e8466966bff017e549df0accb72c5beed615")
        for path in PAGES:
            downloads = [link["href"] for link in self.pages[path].links if "download" in link]
            self.assertIn(RESUME, [local_path(path, href) for href in downloads], str(path))

    def test_fun_vibe_opens_original_playground(self):
        for path in PAGES:
            destinations = {local_path(path, link["href"]) for link in self.pages[path].links}
            self.assertIn(LEGACY, destinations, str(path))

    def test_no_remote_runtime_dependencies(self):
        styles = set()
        for path in PAGES:
            html = path.read_text(encoding="utf-8")
            for marker in ("fonts.googleapis", "cdn.", "YOUR_"):
                self.assertNotIn(marker, html, str(path))
            for ref in self.pages[path].assets:
                asset = local_path(path, ref)
                self.assertIsNotNone(asset, f"{path} → {ref}")
                if asset.suffix == ".css":
                    styles.add(asset)
        for css in styles:
            text = css.read_text(encoding="utf-8")
            for ref in re.findall(r'''url\(\s*["']?([^"')]+?)["']?\s*\)''', text):
                if ref.startswith(("data:", "#")):
                    continue
                asset = local_path(css, ref)
                self.assertTrue(asset and asset.is_relative_to(ROOT) and asset.is_file(), f"{css} → {ref}")

    def test_no_generated_drift(self):
        paths = [*PAGES, ROOT / "sitemap.xml"]
        before = {path: path.read_bytes() for path in paths}
        subprocess.run([sys.executable, "-B", str(ROOT / "scripts/build.py")], check=True)
        for path in paths:
            self.assertTrue(before[path] == path.read_bytes(), f"Rebuild changed {path}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
