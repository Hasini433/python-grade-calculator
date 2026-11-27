# Python Grade Calculator

A simple Python project that calculates student total marks, percentage, and grade.
It includes unit tests with pytest and a GitHub Actions workflow that runs Flake8
and pytest on pushes and pull requests to the `main` branch.

## Run on Windows

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python grade_calculator.py
pytest -v
flake8 grade_calculator.py test_grade_calculator.py
```

## Expected program output

```text
STUDENT GRADE CALCULATOR
------------------------
Marks: [85, 90, 78, 88, 95]
Total Marks: 436
Percentage: 87.2 %
Grade: B
```

## GitHub Actions

Push this project to a GitHub repository on the `main` branch. Open the repository's
Actions tab to see the CI workflow run. The workflow runs Flake8 first and then pytest.
