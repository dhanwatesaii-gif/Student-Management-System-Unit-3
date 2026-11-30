from pathlib import Path
import tempfile
import unittest
from main import main

class CliTests(unittest.TestCase):
    def test_invalid_then_exit(self):
        with tempfile.TemporaryDirectory() as folder:
            answers=iter(['bad','0']); output=[]
            self.assertEqual(main(['--data',str(Path(folder)/'students.json')],lambda _:next(answers),output.append),0)
            self.assertIn('Invalid menu choice.',output)
    def test_corrupt_startup_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'students.json'; p.write_text('bad',encoding='utf-8')
            self.assertEqual(main(['--data',str(p)],output=lambda _:None),1)
            self.assertEqual(p.read_text(),'bad')
    def test_demo_runs(self):
        output=[]; self.assertEqual(main(['--demo'],output=output.append),0)
        self.assertTrue(any('CLASS SUMMARY' in line for line in output))

class PersistenceIntegrationTests(unittest.TestCase):
    def test_full_add_save_reload_update_delete_session(self):
        import json
        from storage import load_data
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'students.json'
            record={'roll':'S900','name':'Integration Learner','department':'CS','semester':1,
                    'marks':{'Python':80},'attendance':{'present':8,'total':10}}
            initial=['1','S900','Integration Learner','CS','1','Python=80','8','10','7','0']
            answers=iter(initial); output=[]
            self.assertEqual(main(['--data',str(path)],lambda _:next(answers),output.append),0)
            self.assertEqual(load_data(path)['S900']['marks']['Python'],80)
            answers=iter(['9','S900','9','10','10','S900','{"Python":90}','7','0'])
            self.assertEqual(main(['--data',str(path)],lambda _:next(answers),output.append),0)
            self.assertEqual(load_data(path)['S900']['attendance']['present'],9)
            self.assertEqual(load_data(path)['S900']['marks']['Python'],90)
            answers=iter(['5','S900','no','5','S900','yes','0','yes'])
            self.assertEqual(main(['--data',str(path)],lambda _:next(answers),output.append),0)
            self.assertEqual(load_data(path),{})
