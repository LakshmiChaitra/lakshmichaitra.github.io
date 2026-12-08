"""Check static hosting contracts, not presentation implementation details."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import unittest, hashlib
ROOT=Path(__file__).resolve().parent.parent
PAGES=[ROOT/'index.html',ROOT/'videos/index.html',*sorted((ROOT/'projects').glob('*/index.html'))]
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__(convert_charrefs=True);self.path=path;self.ids=[];self.refs=[];self.tags=[];self.meta={};self.lang=None
        self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append(tag)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='html':self.lang=a.get('lang')
        if tag=='meta':self.meta[a.get('name',a.get('property'))]=a.get('content')
        for key in ['href','src','poster']:
            if a.get(key):self.refs.append(a[key])

class SiteChecks(unittest.TestCase):
    def test_all_case_routes_present(self):
        self.assertEqual(len(PAGES),14)
        self.assertTrue((ROOT/'.nojekyll').exists())
        self.assertTrue((ROOT/'playground/index.html').exists())
    def test_local_files_and_fragments_resolve(self):
        for path in [*PAGES,ROOT/'playground/index.html']:
            page=Page(path)
            for ref in page.refs:
                u=urlsplit(ref)
                if u.scheme or u.netloc:continue
                dest=(path.parent/unquote(u.path)).resolve() if u.path else path
                if dest.is_dir():dest/='index.html'
                self.assertTrue(dest.is_relative_to(ROOT),str(dest))
                self.assertTrue(dest.is_file(),f'{path.name}: {ref}')
                if u.fragment and dest.suffix=='.html':self.assertIn(unquote(u.fragment),Page(dest).ids,f'{path}: {ref}')
    def test_semantics_and_metadata(self):
        for path in PAGES:
            page=Page(path)
            self.assertEqual(page.lang,'en')
            self.assertEqual(page.tags.count('main'),1)
            self.assertEqual(page.tags.count('h1'),1)
            self.assertEqual(len(page.ids),len(set(page.ids)),str(path))
            for key in ['description','og:title','og:description','og:url','og:image']:self.assertTrue(page.meta.get(key),f'{path}: {key}')
            self.assertTrue((ROOT/'assets/research/social.png').exists())
    def test_resume_is_latest_supplied_pdf(self):
        dest=ROOT/'Lakshmi_Chaitra_Resume.pdf'
        self.assertTrue(dest.read_bytes().startswith(b'%PDF-'))
        self.assertEqual(hashlib.sha256(dest.read_bytes()).hexdigest(),'87bb7fe23a4f6e072f9e80da2e56b611a65a68a127bcbd563ca1c2d730699e67')
        for path in PAGES:self.assertTrue(any('Lakshmi_Chaitra_Resume.pdf' in x for x in Page(path).refs))
    def test_no_remote_runtime_dependencies(self):
        for path in PAGES:
            s=path.read_text()
            self.assertNotIn('fonts.googleapis',s)
            self.assertNotIn('cdn.',s)
            self.assertNotIn('YOUR_',s)
    def test_no_generated_drift(self):
        import subprocess,sys
        before={p:p.read_bytes() for p in PAGES}
        subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True,capture_output=True)
        self.assertEqual(before,{p:p.read_bytes() for p in PAGES})

if __name__=='__main__':unittest.main(verbosity=2)
