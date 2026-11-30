"""Menu-driven student system with explicit save/load and report exports."""
import argparse
import json
from pathlib import Path
from records import add_student,search_student,update_student,delete_student
from storage import save_data,load_data,append_audit,export_csv
from reports import report_card,class_report,save_report

def read_record(input_fn):
    roll=input_fn('Roll: '); name=input_fn('Name: '); department=input_fn('Department: ')
    semester=int(input_fn('Semester (1-12): '))
    marks={}
    for item in input_fn('Subject=mark pairs (e.g. Math=80,Python=90): ').split(','):
        subject,mark=item.split('=',1)
        subject=subject.strip().title()
        if subject in marks: raise ValueError('Duplicate subject')
        marks[subject]=float(mark)
    present=int(input_fn('Sessions present: ')); total=int(input_fn('Total sessions: '))
    return {'roll':roll,'name':name,'department':department,'semester':semester,
            'marks':marks,'attendance':{'present':present,'total':total}}

def main(argv=None,input_fn=input,output=print):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,default=Path('data/students.json'))
    parser.add_argument('--demo',action='store_true',help='Print synthetic sample reports without saving')
    args=parser.parse_args(argv)
    students={}; dirty=False
    try:
        if args.demo:
            students=load_data(Path(__file__).parent/'data/sample_students.json')
            output(class_report(students))
            if students: output(report_card(next(iter(students.values()))))
            return 0
        if args.data.exists(): students=load_data(args.data)
    except (OSError,ValueError,TypeError,UnicodeError) as error:
        output(f'Cannot load data: {error}. Original file was not modified.'); return 1
    output('STUDENT ACADEMIC MANAGEMENT — UNIT 3')
    try:
        while True:
            output('1 Add | 2 List | 3 Search | 4 Update JSON | 5 Delete | 6 Reports | 7 Save | 8 Load | 9 Attendance | 10 Marks | 0 Exit')
            choice=input_fn('Choice: ').strip()
            try:
                action_roll=None
                if choice=='1':
                    student=add_student(students,read_record(input_fn)); action_roll=student['roll']; dirty=True
                    output('Student added.')
                elif choice=='2': output(class_report(students))
                elif choice=='3':
                    student=search_student(students,input_fn('Roll: '))
                    output(report_card(student) if student else 'Student not found.')
                elif choice in ('4','9','10'):
                    roll=input_fn('Roll: ')
                    if choice=='4':
                        changes=json.loads(input_fn('Changes as JSON object (e.g. {"name":"Ada"}): '))
                        if not isinstance(changes,dict): raise ValueError('Changes must be an object')
                    elif choice=='9':
                        changes={'attendance':{'present':int(input_fn('Present: ')),'total':int(input_fn('Total: '))}}
                    else:
                        changes={'marks':json.loads(input_fn('Subject-to-mark JSON object: '))}
                    update_student(students,roll,changes); action_roll=roll.strip().upper(); dirty=True
                    output('Updated.')
                elif choice=='5':
                    roll=input_fn('Roll: ')
                    if input_fn('Confirm delete (yes/no): ').strip().lower()=='yes':
                        delete_student(students,roll); action_roll=roll.strip().upper(); dirty=True; output('Deleted.')
                    else: output('Deletion cancelled.')
                elif choice=='6':
                    # Fixed filenames avoid path traversal through student identifiers.
                    save_report(class_report(students),'reports/generated/class_report.txt')
                    export_csv(students,'reports/generated/academic_records.csv')
                    for index,student in enumerate(sorted(students.values(),key=lambda s:s['roll']),1):
                        save_report(report_card(student),f'reports/generated/report_card_{index:03}.txt')
                    output('Reports exported to reports/generated/.')
                elif choice=='7': save_data(students,args.data); dirty=False; output('Saved.')
                elif choice=='8':
                    if dirty and input_fn('Discard unsaved changes? (yes/no): ').strip().lower()!='yes':
                        output('Load cancelled.'); continue
                    candidate=load_data(args.data); students=candidate; dirty=False; output('Loaded.')
                elif choice=='0':
                    if dirty:
                        answer=input_fn('Unsaved changes. Save before exit? (yes/no/cancel): ').strip().lower()
                        if answer=='yes': save_data(students,args.data); dirty=False
                        elif answer!='no': output('Exit cancelled.'); continue
                    output('Goodbye.'); return 0
                else: output('Invalid menu choice.')
                if action_roll:
                    try: append_audit(args.data.parent/'audit.jsonl',choice,action_roll)
                    except OSError as error: output(f'Warning: operation applied in memory, audit write failed: {error}')
            except (OSError,ValueError,TypeError,UnicodeError) as error:
                output(f'Operation failed: {error}')
    except (EOFError,KeyboardInterrupt):
        output('\nSession interrupted. Unsaved changes were not written.'); return 0

if __name__=='__main__': raise SystemExit(main())
