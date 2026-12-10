# Solution Design

## Flowchart of the main program logic

![Flowchart of the main program logic](flowchart.png)

## Pseudocode

    START
        SET pass_mark = 50
        OPEN the student data file
        IF the file cannot be found THEN
            DISPLAY "Error: file not found"
            STOP
        END IF

        FOR each row in the file
            IF any mark is missing or outside 0 to 100 THEN
                SKIP the row and record a warning
            ELSE
                ADD the student to the student list
            END IF
        END FOR

        DISPLAY the student information and any warning

        FOR each student in the list
            average = (maths + programming + databases) / 3
            IF average >= pass_mark THEN
                result = "Pass"
            ELSE
                result = "Fail"
            END IF
        END FOR

        total = number of students
        class_average = mean of all the averages
        highest = student with the highest average
        lowest = student with the lowest average
        passed = number of students with result "Pass"
        failed = total - passed
        pass_rate = passed / total * 100

        DISPLAY total, class_average, highest, lowest, passed, failed, pass_rate
    END