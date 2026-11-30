"""Procedural student operations; validation is performed before mutation."""
from copy import deepcopy
from validation import (text,integer,calculate_average,calculate_grade,
                        attendance_percentage,validate_date)

FIELDS={'roll','name','department','semester','marks','attendance','registration',
        'dob','address','email','clubs','level'}

def validate_record(record):
    if not isinstance(record,dict): raise ValueError('Student must be an object')
    required={'roll','name','department','semester','marks','attendance'}
    if not required.issubset(record): raise ValueError('Missing required student fields')
    if set(record)-FIELDS: raise ValueError('Unknown student field')
    roll=text(record['roll'],'roll number').upper()
    if not isinstance(record['marks'],dict) or not record['marks']:
        raise ValueError('Marks must be a nonempty subject-to-mark object')
    marks={}
    for subject,mark in record['marks'].items():
        normalized=text(subject,'subject').title()
        if normalized in marks: raise ValueError('Duplicate normalized subject')
        marks[normalized]=mark
    calculate_average(marks)
    attendance=record['attendance']
    if not isinstance(attendance,dict) or set(attendance)!={'present','total'}:
        raise ValueError('Attendance requires present and total')
    attendance_percentage(attendance['present'],attendance['total'])
    email=record.get('email','')
    address=record.get('address','')
    if not isinstance(email,str) or not isinstance(address,str): raise ValueError('Contact fields must be text')
    email=email.strip().lower()
    if email and ('@' not in email or any(c.isspace() for c in email)):
        raise ValueError('Email must contain @ and no whitespace')
    clubs=record.get('clubs',[])
    if not isinstance(clubs,(list,tuple,set)): raise ValueError('Clubs must be a collection')
    level=record.get('level','undergraduate')
    if level not in ('undergraduate','postgraduate'): raise ValueError('Unknown academic level')
    return {'roll':roll,'name':text(record['name'],'name'),
            'department':text(record['department'],'department').upper(),
            'semester':integer(record['semester'],'semester',1,12),'marks':deepcopy(marks),
            'attendance':dict(attendance),'registration':text(record.get('registration','UNASSIGNED'),'registration'),
            'dob':validate_date(record.get('dob','2000-01-01')),
            'address':address.strip(),'email':email,
            'clubs':sorted({text(club,'club').title() for club in clubs}),'level':level}

def add_student(students,record):
    clean=validate_record(record)
    if clean['roll'] in students: raise ValueError('Duplicate roll number')
    students[clean['roll']]=clean
    return deepcopy(clean)

def search_student(students,roll):
    return deepcopy(students.get(text(roll,'roll number').upper()))

def update_student(students,roll,changes):
    key=text(roll,'roll number').upper()
    if key not in students: raise ValueError('Student not found')
    if 'roll' in changes: raise ValueError('Roll number is immutable')
    candidate=deepcopy(students[key]); candidate.update(changes)
    candidate=validate_record(candidate)
    students[key]=candidate
    return deepcopy(candidate)

def delete_student(students,roll):
    key=text(roll,'roll number').upper()
    if key not in students: raise ValueError('Student not found')
    return students.pop(key)

def academic_status(record):
    # Subject failures cannot be hidden by a strong average in other subjects.
    pass_mark=50 if record.get('level')=='postgraduate' else 40
    return 'Pass' if min(record['marks'].values())>=pass_mark else 'Needs support'

def generate_report(students,department=None):
    records=[deepcopy(s) for s in students.values()
             if department is None or s['department']==department.strip().upper()]
    ranked=sorted(records,key=lambda s:(-calculate_average(s['marks']),s['roll']))
    averages=[calculate_average(s['marks']) for s in ranked]
    highest=max(averages) if averages else None
    return {'count':len(ranked),'ranked':ranked,
            'class_average':sum(averages)/len(averages) if averages else None,
            'highest':highest,'lowest':min(averages) if averages else None,
            'toppers':[s['roll'] for s,avg in zip(ranked,averages) if avg==highest]}
