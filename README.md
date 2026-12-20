# EduTrack – Study Task Manager

## 1. Project Overview
EduTrack is a Python-based console application designed to help students organize and manage their study tasks. Users can add tasks, view their task list, mark tasks as completed, delete tasks, and track their study progress.

## 2. Main Features
- Add Study Task
- View My Tasks
- Mark as Completed
- Delete Task
- Study Progress Report
- Save and load tasks using CSV files

## 3. Technologies Used
- Python
- CSV File Handling
- Visual Studio Code

## 4. Data Storage
The program stores study task information in a CSV file named `study_tasks.csv`.

The file contains the following columns:
- subject
- task
- deadline
- completed

## 5. Runtime Environment
- Python 3
- Visual Studio Code or any code editor
- Standard Python libraries only
- No external dependencies required

## 6. How to Run
1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run:

```bash
python3 src/edutrack.py
```

4. Select an option from the menu to use the program.

## 7. Project Structure

```text
EduTrack/
│
├── docs/
│   ├── EduTrack_report_completed.tex
│   ├── EduTrack_report.pdf
│   ├── Dulguun_name_spec.xlsx
│   └── Dulguun_user-scenario2.md.docx
│
├── slides/
│   └── EduTrack_Presentation.pptx
│
├── src/
│   ├── edutrack.py
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

## 8. Demo Situations
- Add a new study task.
- View the task list.
- Mark a task as completed.
- Delete a task.
- Check study progress.
- Enter an invalid deadline to test input validation.

## 9. Demo Video

Watch the EduTrack demonstration video here:

[EduTrack Demo Video](https://youtu.be/tLrZuF1RXeI)
