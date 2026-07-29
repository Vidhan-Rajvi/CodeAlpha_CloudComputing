@echo off
echo Starting Data Redundancy App...

:: Check if the virtual environment folder 'venv' exists
if not exist "venv\" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
)

:: Activate the virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Install required packages
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt

:: Run the Flask application
echo Running app.py...
python app.py

:: Keep the command prompt open in case of an error
pause
