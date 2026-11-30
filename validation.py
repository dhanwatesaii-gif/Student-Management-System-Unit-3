"""Shared input rules; no I/O or global mutable state."""
from datetime import date
import math

def text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{label} must be nonempty text')
    return value.strip()

def number(value, label, lower=0, upper=100):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f'{label} must be numeric')
    if not lower <= value <= upper or not math.isfinite(value):
        raise ValueError(f'{label} must be between {lower} and {upper}')
    return value

def integer(value, label, lower=0, upper=1000000):
    number(value, label, lower, upper)
    if not isinstance(value, int):
        raise ValueError(f'{label} must be a whole number')
    return value

def calculate_average(marks):
    values = list(marks.values()) if isinstance(marks, dict) else list(marks)
    if not values:
        raise ValueError('At least one subject mark is required')
    for mark in values:
        number(mark, 'mark')
    return sum(values) / len(values)

def calculate_grade(average):
    number(average, 'average')
    if average >= 90: return 'A+'
    if average >= 80: return 'A'
    if average >= 70: return 'B'
    if average >= 60: return 'C'
    if average >= 50: return 'D'
    if average >= 40: return 'E'
    return 'F'

def attendance_percentage(present, total):
    integer(present, 'present')
    integer(total, 'total')
    if present > total:
        raise ValueError('Present sessions cannot exceed total sessions')
    return None if total == 0 else present / total * 100

def validate_date(value):
    value = text(value, 'date of birth')
    parsed = date.fromisoformat(value)
    if parsed > date.today():
        raise ValueError('Date of birth cannot be in the future')
    return parsed.isoformat()
