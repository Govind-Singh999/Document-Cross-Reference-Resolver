import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

class Tests(unittest.TestCase):
    def test_resolved(self):
        self.assertEqual(analyze({'sections': [{'id': 'a', 'references': ['b']}, {'id': 'b', 'references': []}]})['resolved'],1)
    def test_missing(self):
        self.assertEqual(analyze({'sections': [{'id': 'a', 'references': ['b']}]})['missing'],[['a', 'b']])
    def test_self(self):
        self.assertEqual(analyze({'sections': [{'id': 'a', 'references': ['a']}]})['self_links'],['a'])
    def test_unreferenced(self):
        self.assertEqual(analyze({'sections': [{'id': 'a', 'references': []}]})['unreferenced'],['a'])
    def test_empty(self):
        self.assertEqual(analyze({'sections': []})['anchors'],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze({'sections': [{'id': 'a', 'references': []}, {'id': 'a', 'references': []}]})
    def test_bad_id(self):
        with self.assertRaises(ValueError): analyze({'sections': [{'id': 'a b', 'references': []}]})
    def test_bad_ref(self):
        with self.assertRaises(ValueError): analyze({'sections': [{'id': 'a', 'references': [None]}]})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
