# My Shangri-La Referendum (MSLR) - Online Voting System

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/engrzani/referendom_app)

🔗 **GitHub Repository:** [https://github.com/engrzani/referendom_app](https://github.com/engrzani/referendom_app)

## Project Overview
The **My Shangri-La Referendum (MSLR)** is a secure, web-based referendum platform built using Django. It enables Shangri-La residents aged 18 and above to participate in referendums on proposed administrative boundary expansions. The system provides secure voter registration with SCC (Shangri-La Citizen Code) validation, anonymous voting, and comprehensive election management capabilities for the Election Commission.

---

## Key Features

### Task 1: Website/Mobile App (80%)

#### 1. Voter Registration & Authentication (30 marks)
- **Email-based Registration**: Email address used as login ID
- **Secure Password Storage**: Django's built-in password hashing (PBKDF2)
- **SCC Validation**: Validates 10-digit Shangri-La Citizen Code against database
- **QR Code Scanning**: Bonus feature for easy SCC input using HTML5 QR scanner
- **Age Verification**: Ensures voters are 18 years or older
- **Error Handling**: 
  - Invalid SCC codes
  - Already used SCC codes
  - Duplicate email addresses
  - Invalid credentials

#### 2. Voter Dashboard (30 marks)
- **Browse Referendums**: View all open and closed referendums
- **Cast Votes**: Select one option per referendum
- **Vote Once**: Each voter can vote only once per referendum
- **Vote Cannot Be Changed**: Once submitted, votes are final
- **Visual Results**: Charts display results for closed referendums (Chart.js)

#### 3. Election Commission Dashboard (20 marks)
- **Default Credentials**: 
  - Email: `ec@referendum.gov.sr`
  - Password: `Shangrilavote&2025@`
- **Create/Edit Referendums**: Full CRUD operations
- **Manage Status**: Open/close referendums
- **View Statistics**: Real-time vote counts and visualizations
- **Auto-close Feature**: Automatically closes when 50% of registered voters vote for an option
- **Read-only After Opening**: Referendum details locked once opened

### Task 2: REST API (20%)

#### API Endpoints:

1. **Get Referendums by Status**
   ```
   GET /mslr/referendums?status=open
   GET /mslr/referendums?status=closed
   ```
   Returns JSON with all referendums matching the status, including vote counts.

2. **Get Specific Referendum**
   ```
   GET /mslr/referendum/{id}/
   ```
   Returns JSON with specific referendum details and vote counts.

---

## Technologies Used

### Backend:
- **Django 4.2**: High-level Python web framework
- **Django REST Framework**: For RESTful API endpoints
- **SQLite**: Default database (can be changed to PostgreSQL/MySQL)
- **Django Authentication**: Built-in user authentication with secure password hashing

### Frontend:
- **HTML5**: Semantic markup
- **CSS3 & Bootstrap 5**: Responsive design framework
- **JavaScript & jQuery**: Interactive components
- **Chart.js**: Data visualization for referendum results
- **Font Awesome**: Icon library
- **HTML5 QR Code Scanner**: QR code scanning functionality

### Bonus Features Implemented:
- ✅ QR Code scanning for SCC input
- ✅ Charts for result visualization (Chart.js)
- ✅ AJAX for form submissions and validations
- ✅ Remember last login email (cookies)
- ✅ Responsive design
- ✅ Real-time vote counting
- ✅ Auto-close at 50% threshold

---

## Installation & Setup

### Prerequisites:
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Extract the Project
```bash
cd mslr_project
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Populate Valid Shangri-La Citizen Codes
```bash
python manage.py populate_sccs
```

This will add the following valid SCCs to the database:
- 1AZN0FXJVM
- JOV50TOSYR
- SDUBJ5IOYB
- YFUVLYBQZR
- IGBQET8OOY
- R2ZHBUYO2V
- Z9HOC1LF4X
- 9IJKHGHJK4
- N5J53QK9FO
- ZDN06T01V9
- 4XRDN9O4AW
- 921664ML8D
- A546AKU16A
- V0GB2G690L
- 12EOU5RGVX
- 0IXYCAH8UW
- GKJ3K1YBGE
- 46HJV9KH1F
- S6K3AV3IVR
- IKKSZYJTSH

### Step 6: Create Election Commission Account
```bash
python manage.py create_ec_account
```

This creates the default EC account:
- **Email**: ec@referendum.gov.sr
- **Password**: Shangrilavote&2025@

### Step 7: Create Superuser (Optional - for Django Admin)
```bash
python manage.py createsuperuser
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

---

## Usage Guide

### For Voters:

1. **Register**:
   - Go to homepage and click "Register Now"
   - Fill in: Email, Full Name, Date of Birth, Password, SCC
   - You can manually enter SCC or scan QR code
   - System validates SCC and age (must be 18+)

2. **Login**:
   - Use your email and password
   - Check "Remember my email" to save email in cookies

3. **Vote**:
   - View all open referendums on your dashboard
   - Select one option per referendum
   - Click "Cast Vote" (vote cannot be changed)
   - View results of closed referendums

4. **Logout**:
   - Click "Logout" in navigation bar

### For Election Commission:

1. **Login**:
   - Go to "EC Login" from homepage
   - Email: ec@referendum.gov.sr
   - Password: Shangrilavote&2025@

2. **Create Referendum**:
   - Click "Create New Referendum"
   - Enter title, description, and at least 2 options
   - Referendum starts in "Draft" status

3. **Edit Referendum**:
   - Can only edit if referendum has never been opened
   - Once opened, title/description/options become read-only

4. **Open/Close Referendum**:
   - Click "Open" to allow voting
   - Click "Close" to manually close
   - Auto-closes when 50% threshold reached

5. **View Statistics**:
   - Real-time vote counts
   - Percentage calculations
   - Visual charts for all referendums

---

## REST API Usage

### 1. Get All Open Referendums:
```bash
GET http://127.0.0.1:8000/mslr/referendums?status=open
```

### 2. Get All Closed Referendums:
```bash
GET http://127.0.0.1:8000/mslr/referendums?status=closed
```

### 3. Get Specific Referendum:
```bash
GET http://127.0.0.1:8000/mslr/referendum/1/
```

All endpoints return JSON data with referendum details and vote counts.

---

## Project Structure

```
mslr_project/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
├── db.sqlite3                         # SQLite database (created after migration)
│
├── mslr/                              # Main project settings
│   ├── __init__.py
│   ├── settings.py                    # Django settings
│   ├── urls.py                        # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── referendum/                        # Main app
│   ├── __init__.py
│   ├── admin.py                       # Django admin configuration
│   ├── apps.py                        # App configuration
│   ├── models.py                      # Database models
│   ├── views.py                       # View functions for web pages
│   ├── api_views.py                   # API view functions
│   ├── forms.py                       # Django forms
│   ├── api_urls.py                    # API URL routing
│   ├── management/
│   │   └── commands/
│   │       ├── populate_sccs.py       # Command to populate SCCs
│   │       └── create_ec_account.py   # Command to create EC account
│   └── migrations/                    # Database migrations
│
├── templates/                         # HTML templates
│   ├── base.html                      # Base template
│   ├── home.html                      # Homepage
│   ├── register.html                  # Voter registration
│   ├── login.html                     # Voter login
│   ├── voter_dashboard.html           # Voter dashboard
│   ├── ec_login.html                  # EC login
│   ├── ec_dashboard.html              # EC dashboard
│   ├── ec_create_referendum.html      # Create referendum
│   └── ec_edit_referendum.html        # Edit referendum
│
└── static/                            # Static files (CSS, JS, images)
    ├── css/
    └── js/
```

---

## Database Schema

### Models:

1. **ShangriLaCitizenCode**
   - code (Primary Key)
   - is_used (Boolean)
   - used_by (Foreign Key to Voter)

2. **Voter**
   - user (OneToOne with Django User)
   - full_name
   - date_of_birth
   - scc (Unique)
   - registered_at

3. **ElectionCommission**
   - user (OneToOne with Django User)
   - created_at

4. **Referendum**
   - title
   - description
   - status (draft/open/closed)
   - created_at
   - opened_at
   - closed_at
   - is_ever_opened

5. **ReferendumOption**
   - referendum (Foreign Key)
   - option_text
   - option_order

6. **Vote**
   - voter (Foreign Key)
   - referendum (Foreign Key)
   - option (Foreign Key)
   - voted_at
   - Unique constraint: (voter, referendum)

---

## Security Features

1. **Password Security**:
   - Django's PBKDF2 algorithm with SHA256 hash
   - Automatic salting
   - 260,000 iterations

2. **CSRF Protection**:
   - Django's built-in CSRF middleware
   - CSRF tokens in all forms

3. **Authentication**:
   - Login required for dashboards
   - Role-based access control (Voter vs EC)

4. **SQL Injection Prevention**:
   - Django ORM automatically escapes queries

5. **XSS Prevention**:
   - Django template auto-escaping

---

## Testing the Application

### Manual Testing Steps:

1. **Test Voter Registration**:
   - Valid SCC: Success
   - Invalid SCC: Error message
   - Already used SCC: Error message
   - Duplicate email: Error message
   - Under 18: Error message
   - Password mismatch: Error message

2. **Test Voter Login**:
   - Valid credentials: Success
   - Invalid credentials: Error message
   - Remember me: Email saved in cookie

3. **Test Voting**:
   - Vote once: Success
   - Vote again: Error message
   - View results: Charts displayed

4. **Test EC Dashboard**:
   - Create referendum: Success
   - Edit before opening: Success
   - Edit after opening: Blocked
   - Open referendum: Success
   - Close referendum: Success
   - Auto-close at 50%: Success

5. **Test REST API**:
   - GET open referendums: Returns JSON
   - GET closed referendums: Returns JSON
   - GET specific referendum: Returns JSON

---

## Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution**: Ensure you've activated the virtual environment and installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "No such table" error
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: "Invalid SCC" during registration
**Solution**: Make sure you've populated the SCCs:
```bash
python manage.py populate_sccs
```

### Issue: Cannot login to EC account
**Solution**: Create the EC account:
```bash
python manage.py create_ec_account
```

---

## Submission Checklist

✅ Complete Django project with all required functionality  
✅ Voter registration with SCC validation  
✅ Voter dashboard with voting capability  
✅ Election Commission dashboard  
✅ REST API endpoints  
✅ Secure password storage  
✅ QR code scanning (Bonus)  
✅ Charts for visualization (Bonus)  
✅ AJAX form validation (Bonus)  
✅ Remember last login (Cookies)  
✅ Responsive design (Bootstrap 5)  
✅ README with deployment instructions  
✅ Database schema and sample data  

---

## Contact

For questions or issues, please contact your course instructor.

---

## License

This project is created for educational purposes as part of university coursework.

---

© 2025 My Shangri-La Referendum System
