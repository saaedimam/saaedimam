import copy
import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('workprint',ROOT/'scripts/workprint.py')
w=importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
DATA=json.loads((ROOT/'assets/workprint/revisions.json').read_text())

class WorkprintTest(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(w.validate(DATA), DATA)
    def test_deterministic(self):
        for theme in w.THEMES:
            self.assertEqual(w.render(DATA,theme),w.render(copy.deepcopy(DATA),theme))
            ET.fromstring(w.render(DATA,theme))
    def test_sha_bits(self):
        self.assertEqual(w.fingerprint('0'*40),[])
        self.assertEqual(len(w.fingerprint('f'*40)),25)
    def test_invalid_sha(self):
        invalid=copy.deepcopy(DATA); invalid['repositories']['fpl-skill'][0][0]='not-a-sha'
        with self.assertRaises(ValueError):w.validate(invalid)
    def test_private_fails_closed(self):
        with patch.object(w,'get_json',return_value={'private':True,'visibility':'private'}):
            with self.assertRaises(ValueError):w.refresh(DATA)
    def test_unchanged_snapshot(self):
        def api(path):
            repo=path.split('/')[3]
            if '/commits?' not in path:return {'private':False,'visibility':'public','full_name':'saaedimam/'+repo}
            return [{'sha':s,'commit':{'committer':{'date':d}}} for s,d in DATA['repositories'][repo]]
        with patch.object(w,'get_json',side_effect=api):self.assertEqual(w.refresh(DATA),DATA)
    def test_changed_snapshot(self):
        changed=copy.deepcopy(DATA['repositories'])
        changed['fpl-skill'][0][0]='a'*40
        def api(path):
            repo=path.split('/')[3]
            if '/commits?' not in path:return {'private':False,'visibility':'public','full_name':'saaedimam/'+repo}
            return [{'sha':s,'commit':{'committer':{'date':d}}} for s,d in changed[repo]]
        with patch.object(w,'get_json',side_effect=api):
            actual=w.refresh(DATA)
        self.assertEqual(actual['repositories'],changed)
        self.assertNotEqual(w.render(actual,'dark'),w.render(DATA,'dark'))
    def test_failed_fetch(self):
        with patch.object(w,'get_json',side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):w.refresh(DATA)
    def test_render_no_external_resources(self):
        for theme in w.THEMES:
            svg=w.render(DATA,theme)
            self.assertNotIn('<script',svg); self.assertNotIn('href=',svg)
            self.assertIn('sampled revisions',svg)
if __name__=='__main__':unittest.main()
