# MSLR Deployment & Testing Guide

## Quick Start (5 Minutes)

### 1. Open Terminal/Command Prompt
Navigate to the project directory:
```bash
cd mslr_project
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py populate_sccs
python manage.py create_ec_account
```

### 4. Run the Server
```bash
python manage.py runserver
```

### 5. Access the Application
Open your browser and go to: **http://127.0.0.1:8000/**

---

## Default Accounts

### Election Commission (EC)
- **Email**: ec@referendum.gov.sr
- **Password**: Shangrilavote&2025@

### Test Voter Registration
Use any of these valid SCCs:
- 1AZN0FXJVM
- JOV50TOSYR
- SDUBJ5IOYB
- (See README.md for complete list)

---

## Testing Checklist

### ✅ Voter Registration (30 marks)
- [ ] Register with valid SCC ✓
- [ ] Register with invalid SCC (should fail) ✓
- [ ] Register with already used SCC (should fail) ✓
- [ ] Register with duplicate email (should fail) ✓
- [ ] Register under 18 years old (should fail) ✓
- [ ] Scan QR code to autofill SCC ✓
- [ ] Password stored securely (hashed) ✓

### ✅ Voter Login & Dashboard (30 marks)
- [ ] Login with valid credentials ✓
- [ ] Login with invalid credentials (should fail) ✓
- [ ] Remember email checkbox works ✓
- [ ] View all open referendums ✓
- [ ] Cast vote (one option per referendum) ✓
- [ ] Vote only once per referendum ✓
- [ ] Cannot change/withdraw vote ✓
- [ ] View closed referendum results with charts ✓

### ✅ Election Commission Dashboard (20 marks)
- [ ] EC login with default credentials ✓
- [ ] Create new referendum ✓
- [ ] Edit referendum (before opening) ✓
- [ ] Cannot edit after opening ✓
- [ ] Open referendum ✓
- [ ] Close referendum manually ✓
- [ ] Auto-close at 50% threshold ✓
- [ ] View vote counts and statistics ✓
- [ ] View charts for all referendums ✓

### ✅ REST API (20 marks)
- [ ] GET /mslr/referendums?status=open ✓
- [ ] GET /mslr/referendums?status=closed ✓
- [ ] GET /mslr/referendum/1/ ✓
- [ ] Returns correct JSON format ✓
- [ ] Shows vote counts ✓

### ✅ Bonus Features
- [ ] QR code scanning ✓
- [ ] Chart.js visualization ✓
- [ ] AJAX form validation ✓
- [ ] Remember last login ✓
- [ ] Responsive design ✓

---

## Testing the REST API

### Using Browser:
1. Open: http://127.0.0.1:8000/mslr/referendums?status=open
2. Open: http://127.0.0.1:8000/mslr/referendum/1/

### Using curl:
```bash
curl http://127.0.0.1:8000/mslr/referendums?status=open
curl http://127.0.0.1:8000/mslr/referendum/1/
```

### Using Postman:
- Import the URLs above as GET requests
- No authentication required for API endpoints

---

## Test Scenarios

### Scenario 1: Complete Voter Journey
1. Register new voter with SCC: 1AZN0FXJVM
2. Login with registered email
3. View open referendums
4. Cast vote
5. Try to vote again (should fail)
6. Logout
7. Login again (email should be remembered)

### Scenario 2: EC Complete Workflow
1. Login as EC
2. Create new referendum with 3 options
3. View referendum in draft status
4. Edit referendum (should work)
5. Open referendum
6. Try to edit again (should be blocked)
7. Monitor votes in real-time
8. Close referendum manually

### Scenario 3: Auto-Close Testing
1. Login as EC
2. Create referendum
3. Open referendum
4. Register 10 voters (using different SCCs)
5. Have 5 voters vote for option 1
6. Referendum should auto-close

---

## Common Issues & Solutions

### Issue 1: Port 8000 already in use
```bash
python manage.py runserver 8080
```

### Issue 2: Static files not loading
```bash
python manage.py collectstatic
```

### Issue 3: Database locked
```bash
# Delete db.sqlite3 and recreate
python manage.py migrate
python manage.py populate_sccs
python manage.py create_ec_account
```

### Issue 4: CSRF token errors
- Clear browser cookies
- Make sure {% csrf_token %} is in all forms

---

## For Production Deployment

### 1. Update settings.py:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = 'generate-new-secret-key'
```

### 2. Use PostgreSQL or MySQL:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mslr_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 3. Collect Static Files:
```bash
python manage.py collectstatic
```

### 4. Use gunicorn or uWSGI:
```bash
pip install gunicorn
gunicorn mslr.wsgi:application
```

---

## Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Edge 90+
- ✅ Safari 14+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

---

## Performance Notes

- SQLite supports up to 1000 voters (for testing)
- For production, use PostgreSQL or MySQL
- Consider caching for high traffic
- Add database indexes for large datasets

---

## Security Checklist

- ✅ Passwords hashed with PBKDF2-SHA256
- ✅ CSRF protection enabled
- ✅ SQL injection prevention (Django ORM)
- ✅ XSS prevention (template auto-escaping)
- ✅ Authentication required for dashboards
- ✅ Role-based access control

---

## Support

If you encounter any issues:
1. Check this guide
2. Review README.md
3. Check Django error messages
4. Verify all migrations are applied
5. Ensure SCCs and EC account are created

---

Good luck with your submission! 🎉
