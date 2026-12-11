import copy, json, subprocess, sys, tempfile, unittest
from zipfile import ZipFile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from render import render
from package_agensi import build, FILES
class TestSkill(unittest.TestCase):
    def setUp(self):self.d=json.loads((ROOT/'examples/demo.json').read_text(encoding='utf-8'))
    def test_valid(self): self.assertEqual(validate(self.d),[])
    def test_bad_source(self):
        self.d['modules'][0]['items'][0]['refs'][0]['source']='missing';self.assertTrue(validate(self.d))
    def test_bad_coverage(self):
        self.d['chapters'][0]['status']='unread';self.assertTrue(validate(self.d))
    def test_duplicate(self):
        self.d['modules'][0]['items'][1]['id']=self.d['modules'][0]['items'][0]['id'];self.assertTrue(validate(self.d))
    def test_bad_related(self):
        self.d['modules'][0]['items'][0]['related']=['missing'];self.assertTrue(validate(self.d))
    def test_render_escape(self):
        self.d['modules'][0]['items'][0]['body']='<script>alert(1)</script>';page,md=render(self.d,'A3',6);self.assertIn('&lt;script&gt;',page);self.assertNotIn('<script>',page);self.assertIn('K0101',md)
    def test_all_items_render(self):
        page,md=render(self.d,'A4',4)
        for m in self.d['modules']:
            for k in m['items']:self.assertIn(k['id'],page);self.assertIn(k['id'],md)
        self.assertIn('@page{size:A4 landscape',page)
    def test_interactive_reader(self):
        page,md=render(self.d,'A3',6)
        for control in ('reader-search','reader-priority','reader-module','reader-theme','reader-review','reader-expand','reader-collapse','reader-reset','reader-count'):
            self.assertIn(control,page)
        self.assertIn('class="reader-tools"',page)
        self.assertIn('type="text/javascript"',page)
        self.assertIn('.module[hidden],.item[hidden],.module.collapsed .item{display:block!important}',page)
        self.assertIn('pool.slice(0,5)',page)
        self.assertNotIn('<script src=',page)
        self.assertNotIn('reader-tools',md)
        for i,m in enumerate(self.d['modules']):
            self.assertIn(f'data-module="{i}"',page)
            for item in m['items']:
                self.assertEqual(page.count(f'id="{item["id"]}"'),1)
    def test_language(self):
        english=json.loads((ROOT/'examples/demo.en.json').read_text(encoding='utf-8'))
        self.assertEqual(validate(english),[])
        page,md=render(english,'A4',4)
        self.assertIn('Chapter coverage',page)
        self.assertIn('Source index',md)
        self.assertNotIn('章节覆盖',page)
    def test_full_requires_covered(self):
        for chapter in self.d['chapters']:
            chapter['status']='excluded'
        self.assertIn('full scope requires at least one covered chapter',validate(self.d))
    def test_bad_status_type(self):
        self.d['chapters'][0]['status']=[]
        self.assertTrue(validate(self.d))
    def test_agensi_package(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            archive=build(root/'package.zip')
            other=build(root/'second.zip')
            self.assertEqual(archive.read_bytes(),other.read_bytes())
            with ZipFile(archive) as z:
                self.assertEqual(set(z.namelist()),set(FILES))
                self.assertTrue(z.read('SKILL.md').startswith(b'---'))
                for name in ('validate','render'):
                    (root/(name+'_isolated.py')).write_bytes(z.read('scripts/'+name+'.py'))
            source=root/'book.json'
            source.write_text(json.dumps(self.d,ensure_ascii=False),encoding='utf-8')
            subprocess.run([sys.executable,str(root/'validate_isolated.py'),str(source)],check=True,cwd=root,capture_output=True)
            out=root/'output'
            subprocess.run([sys.executable,str(root/'render_isolated.py'),str(source),'--out',str(out),'--paper','A4','--columns','4'],check=True,cwd=root,capture_output=True)
            expected_page,expected_md=render(self.d,'A4',4)
            self.assertEqual((out/'cheatsheet.html').read_text(encoding='utf-8'),expected_page)
            self.assertEqual((out/'cheatsheet.md').read_text(encoding='utf-8'),expected_md)
if __name__=='__main__':unittest.main()
