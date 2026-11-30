# Algorithm and pseudocode collection

These design notes describe the delivered implementation. Unit-specific scope and exceptions are stated below; diagrams are in `flowcharts/`.

## 1. Add student

1. Read student fields and normalize the roll number.
2. Reject a duplicate roll, blank required text, or invalid academic values.
3. Build the complete validated record; insert it only after every check passes.

![Add student flowchart](flowcharts/01_add_student.svg)

```text
PROCEDURE ADD_STUDENT
    READ inputs or select current collection
    IF Roll is unique and every field valid THEN
        INSERT THE COMPLETE STUDENT RECORD
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 2. Search student

1. Read and normalize the roll number.
2. Look up the matching record.
3. Display the matching student or a clear not-found message.

![Search student flowchart](flowcharts/02_search_student.svg)

```text
PROCEDURE SEARCH_STUDENT
    READ inputs or select current collection
    IF Matching roll exists THEN
        DISPLAY THE MATCHING STUDENT
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 3. Update record

1. Normalize the roll and locate the existing student.
2. Merge proposed changes into a temporary copy; reject identity changes and invalid values.
3. Replace the existing record only after validation succeeds.

![Update record flowchart](flowcharts/03_update_record.svg)

```text
PROCEDURE UPDATE_RECORD
    READ inputs or select current collection
    IF Record exists and proposed changes are valid THEN
        REPLACE THE RECORD WITH THE VALIDATED COPY
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 4. Delete record

1. Normalize the roll and locate the existing student.
2. The console asks for confirmation before deletion.
3. Remove exactly the requested key; otherwise retain the data.

![Delete record flowchart](flowcharts/04_delete_record.svg)

```text
PROCEDURE DELETE_RECORD
    READ inputs or select current collection
    IF Record exists and deletion confirmed THEN
        REMOVE THE REQUESTED RECORD
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 5. Calculate average

1. Require at least one finite mark in the range 0 to 100.
2. Sum marks and divide by the number of subjects.
3. Return the unrounded average; round only when displaying.

![Calculate average flowchart](flowcharts/05_calculate_average.svg)

```text
PROCEDURE CALCULATE_AVERAGE
    READ inputs or select current collection
    IF At least one valid mark THEN
        AVERAGE = SUM(MARKS) / COUNT(MARKS)
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 6. Calculate grade

1. Validate that the average is between 0 and 100.
2. Check thresholds in descending order: 90 A+, 80 A, 70 B, 60 C, 50 D, 40 E.
3. Use F below 40; display the resulting grade.

![Calculate grade flowchart](flowcharts/06_calculate_grade.svg)

```text
PROCEDURE CALCULATE_GRADE
    READ inputs or select current collection
    IF Average is valid (0 to 100) THEN
        APPLY DESCENDING THRESHOLDS AND DISPLAY GRADE
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 7. Attendance tracking

1. Read cumulative present and total sessions.
2. Require nonnegative whole numbers, present no greater than total.
3. Use unknown attendance when total is zero; otherwise present/total times 100.

![Attendance tracking flowchart](flowcharts/07_attendance_tracking.svg)

```text
PROCEDURE ATTENDANCE_TRACKING
    READ inputs or select current collection
    IF Session counts are valid THEN
        RECORD COUNTS AND CALCULATE PERCENTAGE / N/A
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 8. Save data

1. Validate every record before opening a replacement snapshot.
2. Serialize schema-versioned JSON to a temporary file in the destination directory.
3. Flush and replace the snapshot atomically; retain the old snapshot if replacement fails.

![Save data flowchart](flowcharts/08_save_data.svg)

```text
PROCEDURE SAVE_DATA
    READ inputs or select current collection
    IF All records valid and target writable THEN
        WRITE TEMPORARY SNAPSHOT AND ATOMICALLY REPLACE
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 9. Load data

1. Open and parse the JSON snapshot.
2. Require schema version 1, unique rolls, and valid records.
3. Replace in-memory data only when the entire candidate file is valid.

![Load data flowchart](flowcharts/09_load_data.svg)

```text
PROCEDURE LOAD_DATA
    READ inputs or select current collection
    IF File exists and all records valid THEN
        REPLACE MEMORY WITH THE VALIDATED COLLECTION
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 10. Generate reports

1. Calculate each student average and sort descending with roll as tie-breaker.
2. Include all highest-average ties; aggregate totals with equal weight per student.
3. Display the summary and optionally export text/CSV in persistent units.

![Generate reports flowchart](flowcharts/10_generate_reports.svg)

```text
PROCEDURE GENERATE_REPORTS
    READ inputs or select current collection
    IF Records are available THEN
        CALCULATE, RANK, AND DISPLAY/EXPORT REPORT
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 11. Generate report card

1. Locate a student by roll.
2. Calculate marks, average, grade, per-subject pass status, and attendance.
3. Format the report with clear headings; save text if requested.

![Generate report card flowchart](flowcharts/11_generate_report_card.svg)

```text
PROCEDURE GENERATE_REPORT_CARD
    READ inputs or select current collection
    IF Student exists THEN
        FORMAT AND DISPLAY STUDENT REPORT CARD
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 12. Display menu

1. Print the numbered menu.
2. Read a choice; dispatch only supported operations.
3. Return to the menu after an operation; exit only on the exit option.

![Display menu flowchart](flowcharts/12_display_menu.svg)

```text
PROCEDURE DISPLAY_MENU
    READ inputs or select current collection
    IF Choice is a supported option THEN
        DISPATCH CHOICE AND RETURN TO MENU
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## 13. Exit system

1. Read the exit choice.
2. For persistent versions, ask whether to save dirty data, discard it, or cancel exit.
3. Close the loop only after the choice is resolved; Unit 1/2 intentionally discard memory.

![Exit system flowchart](flowcharts/13_exit_system.svg)

```text
PROCEDURE EXIT_SYSTEM
    READ inputs or select current collection
    IF Exit is confirmed / no pending changes THEN
        END THE APPLICATION LOOP
    ELSE
        DISPLAY error, empty result, or cancellation
        KEEP original state unchanged
    END IF
    RETURN result / return to caller
END PROCEDURE
```

## Exact numerical rules

```text
AVERAGE(marks):
    REQUIRE length(marks) > 0 AND each finite mark is between 0 and 100
    RETURN SUM(marks) / LENGTH(marks)

GRADE(average):
    IF average >= 90 RETURN A+
    ELSE IF average >= 80 RETURN A
    ELSE IF average >= 70 RETURN B
    ELSE IF average >= 60 RETURN C
    ELSE IF average >= 50 RETURN D
    ELSE IF average >= 40 RETURN E
    ELSE RETURN F

ATTENDANCE(present,total):
    REQUIRE integer counts AND 0 <= present <= total
    IF total = 0 RETURN UNKNOWN
    RETURN present / total * 100
```

The grade is based on the unrounded average. Persistent versions additionally report per-subject failures (undergraduate pass mark 40, postgraduate pass mark 50). Unknown attendance is never silently changed into zero.
