@echo off
echo ====================================
echo MSLR Project - Quick Test Script
echo ====================================
echo.

cd mslr_project

echo [1/5] Checking database status...
python -c "import django; import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mslr.settings'); django.setup(); from referendum.models import *; print('  SCCs:', ShangriLaCitizenCode.objects.count()); print('  Voters:', Voter.objects.count()); print('  Referendums:', Referendum.objects.count()); print('  EC Accounts:', ElectionCommission.objects.count())"
echo.

echo [2/5] Testing migrations...
python manage.py migrate --check
echo.

echo [3/5] Checking for errors...
python manage.py check
echo.

echo [4/5] Collecting static files...
python manage.py collectstatic --noinput --clear
echo.

echo [5/5] Starting development server...
echo.
echo ====================================
echo Server will start at: http://127.0.0.1:8000/
echo ====================================
echo.
echo EC Login: ec@referendum.gov.sr / Shangrilavote^&2025@
echo Test SCC: 1AZN0FXJVM
echo.
echo Press CTRL+C to stop the server
echo ====================================
echo.

python manage.py runserver
