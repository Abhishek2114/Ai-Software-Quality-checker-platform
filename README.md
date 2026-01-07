# AI-Driven SQA Platform

A professional, production-ready Software Quality Assurance Platform built with Flask. Features modern UI, session-based authentication, rule-based AI test case generation, and comprehensive analytics dashboard.

## ✨ Features

- 🔐 **Session-based Authentication** - Secure login system with password hashing
- 🎨 **Modern UI/UX** - Professional Bootstrap-based interface with responsive design
- 🤖 **Rule-based AI Test Generation** - Intelligent test case generation from requirements (100% offline)
- ✅ **Mock Test Execution** - Realistic test execution simulation (no browser required)
- 📊 **Analytics Dashboard** - Comprehensive QA metrics with visual indicators
- 📄 **PDF Reports** - Automated report generation with test execution data
- 🗄️ **SQLite Database** - Persistent data storage for test cases and results
- 🔄 **Seamless Navigation** - Intuitive page flow with protected routes

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation & Run

**Option 1: Using the run script (Recommended)**
```bash
chmod +x run.sh
./run.sh
```

**Option 2: Manual setup**
```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python web_app.py
```

The application will start at **http://localhost:5001** (default port changed to avoid macOS AirPlay conflicts)

**Note:** You can customize the port by setting the `PORT` environment variable:
```bash
PORT=8080 python web_app.py
```

### Default Login Credentials
- **Username:** `admin`
- **Password:** `admin123`

## 📖 Usage Guide

### 1. Login
- Navigate to http://localhost:5000
- You'll be redirected to the login page
- Enter credentials and click "Login"

### 2. Generate Test Cases
- On the home page, enter software requirements (one per line)
- Example:
  ```
  User shall be able to login with valid credentials
  System must validate email format during registration
  User should be able to search for products
  ```
- Click "Generate Test Cases"
- Test cases will appear with steps and expected results

### 3. Execute Tests
- Select test cases using checkboxes
- Click "Run Selected Tests"
- Tests execute in mock mode (simulated)

### 4. View Dashboard
- Click "Dashboard" in the navigation bar
- View comprehensive metrics:
  - Total test runs
  - Pass/fail statistics
  - Pass rate percentage
  - Average execution time
  - Total test cases

### 5. Generate Reports
- Click "Reports" in the navigation bar
- Download PDF report with test execution analytics

### 6. Logout
- Click "Logout" in the navigation bar
- Session is cleared and you're redirected to login

## 📁 Project Structure

```
├── web_app.py                      # Main Flask application with routes & auth
├── models.py                       # Database models (User, TestCase, TestRun, Result)
├── reports.py                      # PDF report generation
├── requirements.txt                # Python dependencies
├── run.sh                         # Setup and run script
├── ai_test_case_generator/
│   └── test_case_generator.py     # Rule-based AI test case generation
├── selenium_automation/
│   └── tests/
│       └── test_executor.py       # Mock test executor (offline mode)
├── qa_analytics_dashboard/
│   └── metrics.py                 # Metrics calculation
├── templates/
│   ├── base.html                  # Base template with navbar
│   ├── login.html                 # Login page
│   ├── index.html                 # Requirements & test cases page
│   ├── dashboard.html             # Analytics dashboard
│   └── reports.html               # Reports page
├── static/
│   └── report.pdf                 # Generated PDF reports
└── instance/
    └── sqa.db                     # SQLite database
```

## 🔒 Authentication & Security

- **Session-based Authentication**: Uses Flask sessions for user management
- **Password Hashing**: Passwords are hashed using Werkzeug's password hashing
- **Protected Routes**: All internal pages require authentication
- **Auto-redirect**: Unauthenticated users are automatically redirected to login
- **Session Persistence**: Sessions persist across page refreshes

## 🎨 UI/UX Features

- **Modern Bootstrap 5 Design**: Professional, responsive interface
- **Gradient Themes**: Beautiful color schemes throughout
- **Icon Integration**: Bootstrap Icons for better visual communication
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Card-based Design**: Clean, organized information display
- **Flash Messages**: User-friendly success/error notifications
- **Intuitive Navigation**: Easy page-to-page flow

## 🔧 Technical Details

### Technologies Used
- **Flask 2.3.3** - Web framework
- **Flask-SQLAlchemy 3.0.5** - ORM for database operations
- **ReportLab 4.0.7** - PDF generation
- **Werkzeug 2.3.7** - Password hashing and utilities
- **Bootstrap 5.3.0** - UI framework (CDN)
- **Bootstrap Icons 1.10.0** - Icon library (CDN)

### Key Components

1. **User Model**: Stores user credentials with hashed passwords
2. **TestCase Model**: Stores generated test cases
3. **TestRun Model**: Tracks test execution results
4. **Result Model**: Stores individual step results
5. **Authentication Decorator**: `@login_required` protects routes
6. **Rule-based Generator**: Analyzes requirements and generates test cases
7. **Mock Executor**: Simulates test execution without browser

## 🎯 Page Flow

```
Login Page → Home (Requirements) → Test Generation
                ↓
          Dashboard ← Reports
```

1. **Login** → User authenticates
2. **Home** → Generate test cases from requirements
3. **Dashboard** → View analytics and metrics
4. **Reports** → Download PDF reports

## 📝 Notes

- **Offline Operation**: No external APIs required - works completely offline
- **Demo-Safe**: Mock test execution - no actual browser automation needed
- **Production-Ready**: Clean code, error handling, and user feedback
- **Port Configuration**: Default port is 5000. If in use, edit `web_app.py` line 169

## 🐛 Troubleshooting

**Port 5000 in use?**
- Edit `web_app.py` line 169, change `port=5000` to another port (e.g., `port=5001`)

**Database errors?**
- Delete `instance/sqa.db` and restart the app (it will recreate)

**Import errors?**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Session not persisting?**
- Ensure Flask secret key is set (already configured in `web_app.py`)

## 📄 License

This is a college-level project for educational purposes.

---

**Built with ❤️ for Software Quality Assurance**
