@echo off
REM TravelHub Django Setup & Run Script

echo.
echo ========================================
echo   TravelHub Django Setup
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -q -r requirements.txt

REM Run migrations
echo Setting up database...
python manage.py migrate

REM Create superuser if needed
echo.
echo Would you like to create a superuser (admin) account? (Y/N)
set /p CREATE_ADMIN=

if /i "%CREATE_ADMIN%"=="Y" (
    python manage.py createsuperuser
)

REM Start server
echo.
echo ========================================
echo   Starting TravelHub Server
echo ========================================
echo.
echo Server URL: http://localhost:8000
echo Admin URL: http://localhost:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver
