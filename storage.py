"""Validated UTF-8 JSON snapshots, append-only audit events, and CSV exports."""
import csv
import json
import os
from pathlib import Path
import tempfile
from datetime import datetime,timezone
from records import validate_record, add_student
from validation import calculate_average,calculate_grade,attendance_percentage

def load_data(path):
    with open(path,'r',encoding='utf-8') as source:
        payload=json.load(source)
    if not isinstance(payload,dict) or payload.get('schema_version')!=1 or not isinstance(payload.get('students'),list):
        raise ValueError('Unsupported or malformed data file')
    students={}
    for record in payload['students']: add_student(students,record)
    return students

def save_data(students,path):
    path=Path(path)
    clean={}
    for key,record in students.items():
        candidate=validate_record(record)
        if key!=candidate['roll']: raise ValueError('Record key/roll mismatch')
        add_student(clean,candidate)
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=None
    try:
        # Same-directory replacement avoids leaving a partial snapshot on write failure.
        with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=path.parent,
                                          prefix='.students-',suffix='.tmp',delete=False) as target:
            temporary=Path(target.name)
            json.dump({'schema_version':1,'students':list(clean.values())},target,indent=2,allow_nan=False)
            target.write('\n'); target.flush(); os.fsync(target.fileno())
        os.replace(temporary,path)
    finally:
        if temporary is not None and temporary.exists(): temporary.unlink()

def append_audit(path,action,roll):
    # Deliberately omits names, contact data, marks, and dates of birth.
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    event={'at':datetime.now(timezone.utc).isoformat(),'action':action,'roll':roll}
    with open(path,'a',encoding='utf-8') as target:
        target.write(json.dumps(event)+'\n')

def safe_cell(value):
    # Prevent formula interpretation if exported text is opened in a spreadsheet.
    value=str(value)
    return "'"+value if value.lstrip().startswith(('=','+','-','@')) else value

def export_csv(students,path):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    # Long format preserves subject-level information for Unit 5.
    with open(path,'w',encoding='utf-8',newline='') as target:
        writer=csv.writer(target)
        writer.writerow(['roll','name','department','semester','level','subject','mark','present','total'])
        for record in sorted(students.values(),key=lambda s:s['roll']):
            s=validate_record(record)
            for subject,mark in s['marks'].items():
                writer.writerow([safe_cell(s['roll']),safe_cell(s['name']),safe_cell(s['department']),
                                 s['semester'],s['level'],safe_cell(subject),mark,
                                 s['attendance']['present'],s['attendance']['total']])
