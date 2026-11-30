import copy
import csv
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from records import add_student,search_student,update_student,delete_student,generate_report
from storage import save_data,load_data,export_csv,append_audit
from reports import report_card

def sample(roll='S01'):
    return dict(roll=roll,name='Ada',department='CS',semester=1,
                marks={'Math':60,'Python':80,'Statistics':100},attendance={'present':8,'total':10})

class RecordTests(unittest.TestCase):
    def test_crud_and_no_reference_leak(self):
        students={}; add_student(students,sample())
        result=search_student(students,'s01'); result['marks']['Math']=0
        self.assertEqual(students['S01']['marks']['Math'],60)
        update_student(students,'s01',{'name':'Ada Updated'})
        self.assertEqual(students['S01']['name'],'Ada Updated')
        delete_student(students,'S01'); self.assertEqual(students,{})
    def test_duplicate_invalid_and_transactional_update(self):
        students={}; add_student(students,sample())
        with self.assertRaises(ValueError): add_student(students,sample())
        before=copy.deepcopy(students)
        with self.assertRaises(ValueError): update_student(students,'S01',{'marks':{'Math':101}})
        self.assertEqual(students,before)
        for changes in ({'roll':'S02'},{'unknown':1}):
            with self.assertRaises(ValueError): update_student(students,'S01',changes)
    def test_reports_and_missing(self):
        students={}; add_student(students,sample()); add_student(students,sample('S02'))
        report=generate_report(students)
        self.assertEqual(report['toppers'],['S01','S02'])
        self.assertEqual(report['class_average'],80)
        self.assertIn('Grade: A',report_card(students['S01']))
        self.assertEqual(generate_report({})['count'],0)
        self.assertIsNone(search_student(students,'missing'))
        with self.assertRaises(ValueError): delete_student(students,'missing')

class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.root=Path(self.temp.name)
        self.students={}; add_student(self.students,sample())
    def tearDown(self): self.temp.cleanup()
    def test_roundtrip_and_update(self):
        p=self.root/'nested'/'students.json'; save_data(self.students,p)
        self.assertEqual(load_data(p),self.students)
        update_student(self.students,'S01',{'name':'New'})
        save_data(self.students,p); self.assertEqual(load_data(p)['S01']['name'],'New')
    def test_missing_corrupt_and_duplicate_file(self):
        p=self.root/'missing'
        with self.assertRaises(FileNotFoundError): load_data(p)
        p.write_text('{bad',encoding='utf-8')
        with self.assertRaises(ValueError): load_data(p)
        p.write_text(json.dumps({'schema_version':1,'students':[sample(),sample()]}),encoding='utf-8')
        with self.assertRaises(ValueError): load_data(p)
    def test_failed_replace_preserves_snapshot(self):
        p=self.root/'students.json'; save_data(self.students,p); before=p.read_bytes()
        with patch('storage.os.replace',side_effect=PermissionError('denied')):
            with self.assertRaises(PermissionError): save_data(self.students,p)
        self.assertEqual(p.read_bytes(),before)
        self.assertFalse(list(self.root.glob('.students-*')))
    def test_csv_preserves_subjects_and_neutralizes_formula(self):
        self.students['S01']['name']='=1+1'
        p=self.root/'data.csv'; export_csv(self.students,p)
        with p.open(newline='',encoding='utf-8') as source: rows=list(csv.DictReader(source))
        self.assertEqual(len(rows),3); self.assertEqual(rows[0]['name'],"'=1+1")
        self.assertEqual({r['subject'] for r in rows},{'Math','Python','Statistics'})
    def test_audit_appends(self):
        p=self.root/'audit.jsonl'; append_audit(p,'add','S01'); append_audit(p,'update','S01')
        events=[json.loads(line) for line in p.read_text().splitlines()]
        self.assertEqual(len(events),2); self.assertEqual(events[1]['action'],'update')
