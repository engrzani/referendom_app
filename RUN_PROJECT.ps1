# MSLR Project - Quick Test Script (PowerShell)

Write-Host "====================================" -ForegroundColor Cyan
Write-Host "MSLR Project - Quick Test Script" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

Set-Location mslr_project

Write-Host "[1/5] Checking database status..." -ForegroundColor Yellow
python -c "import django; import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mslr.settings'); django.setup(); from referendum.models import *; print('  SCCs:', ShangriLaCitizenCode.objects.count()); print('  Voters:', Voter.objects.count()); print('  Referendums:', Referendum.objects.count()); print('  EC Accounts:', ElectionCommission.objects.count())"
Write-Host ""

Write-Host "[2/5] Testing migrations..." -ForegroundColor Yellow
python manage.py migrate --check
Write-Host ""

Write-Host "[3/5] Checking for errors..." -ForegroundColor Yellow
python manage.py check
Write-Host ""

Write-Host "[4/5] Collecting static files..." -ForegroundColor Yellow
python manage.py collectstatic --noinput --clear
Write-Host ""

Write-Host "[5/5] Starting development server..." -ForegroundColor Yellow
Write-Host ""
Write-Host "====================================" -ForegroundColor Green
Write-Host "Server will start at: http://127.0.0.1:8000/" -ForegroundColor Green
Write-Host "====================================" -ForegroundColor Green
Write-Host ""
Write-Host "EC Login: ec@referendum.gov.sr / Shangrilavote&2025@" -ForegroundColor White
Write-Host "Test SCC: 1AZN0FXJVM" -ForegroundColor White
Write-Host ""
Write-Host "Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host "====================================" -ForegroundColor Green
Write-Host ""

python manage.py runserver
