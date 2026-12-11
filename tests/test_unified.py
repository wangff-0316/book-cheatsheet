import json
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from render import render
from render_essential import render_essential
from render_unified import render_unified

class Frames(HTMLParser):
    def __init__(self):
        super().__init__()
        self.frames={}
    def handle_starttag(self,tag,attrs):
        if tag=='iframe':
            a=dict(attrs)
            self.frames[a['id']]=a

class TestUnified(unittest.TestCase):
    def test_preserves_both(self):
        book=json.loads((ROOT/'examples/demo.json').read_text(encoding='utf-8'))
        essential=json.loads((ROOT/'examples/essential.demo.json').read_text(encoding='utf-8'))
        full_html,_=render(book,'A3',6)
        essential_html,_=render_essential(book,essential)
        page=render_unified(full_html,essential_html,title=book['title'],language='zh-CN')
        p=Frames();p.feed(page)
        self.assertEqual(p.frames['full-view']['srcdoc'],full_html)
        self.assertEqual(p.frames['essential-view']['srcdoc'],essential_html)
        self.assertIn('hidden',p.frames['full-view'])
        self.assertNotIn('hidden',p.frames['essential-view'])
        self.assertIn('beforeprint',page)
        self.assertIn('核心精华',page)
    def test_invalid_document(self):
        with self.assertRaises(ValueError):render_unified('not html','not html')

if __name__=='__main__':unittest.main()
