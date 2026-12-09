import copy, json, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from render import render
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
if __name__=='__main__':unittest.main()
