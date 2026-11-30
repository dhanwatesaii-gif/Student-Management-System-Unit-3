"""Human-readable report cards and ranked class reports."""
from pathlib import Path
from records import generate_report,academic_status
from validation import calculate_average,calculate_grade,attendance_percentage

def report_card(student):
    average=calculate_average(student['marks'])
    attendance=attendance_percentage(**student['attendance'])
    lines=['STUDENT ACADEMIC REPORT', '='*44,
           f"Roll: {student['roll']}   Name: {student['name']}",
           f"Department: {student['department']}   Semester: {student['semester']}",
           f"Level: {student.get('level','undergraduate')}", 'Subjects:']
    lines += [f'  {i}. {subject}: {mark:.2f}/100'
              for i,(subject,mark) in enumerate(student['marks'].items(),1)]
    lines += [f'Average: {average:.2f}',f'Grade: {calculate_grade(average)}',
              f'Status: {academic_status(student)}',
              'Attendance: '+('N/A (no sessions recorded)' if attendance is None else f'{attendance:.2f}%')]
    return '\n'.join(lines)+'\n'

def class_report(students):
    summary=generate_report(students)
    lines=['CLASS SUMMARY',f"Students: {summary['count']}"]
    if summary['count']:
        lines += [f"Class average (equal weight per student): {summary['class_average']:.2f}",
                  f"Highest: {summary['highest']:.2f}; lowest: {summary['lowest']:.2f}",
                  'Topper roll numbers: '+', '.join(summary['toppers'])]
    for student in summary['ranked']:
        lines.append(f"{student['roll']} | {student['name']} | {calculate_average(student['marks']):.2f} | {calculate_grade(calculate_average(student['marks']))}")
    return '\n'.join(lines)+'\n'

def save_report(text,path):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with open(path,'w',encoding='utf-8') as target: target.write(text)
