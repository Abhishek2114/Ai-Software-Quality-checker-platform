from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from functools import wraps
from models import db, TestCase, TestRun, Result, User
from ai_test_case_generator.test_case_generator import generate_test_cases
from selenium_automation.tests.test_executor import TestExecutor
from qa_analytics_dashboard.metrics import calculate_metrics
from reports import generate_report
import os

app = Flask(__name__)
# Secret key for sessions
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'ai-sqa-platform-secret-key-2024-dev')
# Use instance folder for database
os.makedirs('instance', exist_ok=True)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(os.path.abspath('instance'), 'sqa.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def init_default_user():
    """Initialize default user if no users exist"""
    if User.query.count() == 0:
        default_user = User(username='admin')
        default_user.set_password('admin123')
        db.session.add(default_user)
        db.session.commit()

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Please enter both username and password', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    # If already logged in, redirect to home
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout and clear session"""
    session.clear()
    flash('You have been logged out successfully', 'info')
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    """Main requirements and test cases page"""
    test_cases = TestCase.query.order_by(TestCase.created_at.desc()).all()
    return render_template('index.html', test_cases=test_cases, username=session.get('username'))

@app.route('/generate_test_cases', methods=['POST'])
@login_required
def generate_test_cases_route():
    """Generate test cases from requirements"""
    requirement = request.form.get('requirement')
    if not requirement:
        flash('Requirement is required', 'error')
        return redirect(url_for('index'))

    try:
        test_cases_data = generate_test_cases(requirement)
        count = 0
        for tc_data in test_cases_data:
            tc = TestCase(
                title=tc_data['title'],
                description=tc_data['description'],
                steps=tc_data['steps'],
                expected_result=tc_data['expected_result']
            )
            db.session.add(tc)
            count += 1
        db.session.commit()
        flash(f'Successfully generated {count} test case(s)!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error generating test cases: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/run_tests', methods=['POST'])
@login_required
def run_tests():
    """Execute selected test cases"""
    test_case_ids = request.form.getlist('test_case_ids')
    if not test_case_ids:
        flash('Please select at least one test case to run', 'error')
        return redirect(url_for('index'))

    try:
        executor = TestExecutor()
        executed_count = 0
        for tc_id in test_case_ids:
            tc = TestCase.query.get(int(tc_id))
            if tc:
                run = TestRun(test_case_id=tc.id, status='running')
                db.session.add(run)
                db.session.commit()
                result = executor.execute_test(tc)
                run.status = result['status']
                run.execution_time = result['execution_time']
                run.error_message = result.get('error')
                for step_result in result['steps']:
                    res = Result(
                        test_run_id=run.id,
                        step=step_result['step'],
                        status=step_result['status'],
                        details=step_result.get('details')
                    )
                    db.session.add(res)
                executed_count += 1
        
        db.session.commit()
        flash(f'Successfully executed {executed_count} test case(s)! View results in Test Runs.', 'success')
        return redirect(url_for('test_runs'))
    except Exception as e:
        db.session.rollback()
        flash(f'Error executing tests: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """QA Analytics Dashboard"""
    metrics = calculate_metrics()
    return render_template('dashboard.html', metrics=metrics, username=session.get('username'))

@app.route('/test_runs')
@login_required
def test_runs():
    """View test execution history"""
    recent_runs = TestRun.query.order_by(TestRun.run_at.desc()).limit(50).all()
    return render_template('test_runs.html', test_runs=recent_runs, username=session.get('username'))

@app.route('/test_run/<int:run_id>')
@login_required
def test_run_detail(run_id):
    """View detailed test run results"""
    test_run = TestRun.query.get_or_404(run_id)
    results = Result.query.filter_by(test_run_id=run_id).order_by(Result.id).all()
    return render_template('test_run_detail.html', test_run=test_run, results=results, username=session.get('username'))

@app.route('/reports')
@login_required
def reports():
    """Generate and view reports"""
    try:
        with app.app_context():
            report_path = generate_report()
        return render_template('reports.html', report_path=report_path, username=session.get('username'))
    except Exception as e:
        flash(f'Error generating report: {str(e)}', 'error')
        return redirect(url_for('dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_default_user()
    
    # Allow port to be configured via environment variable (default: 5001 to avoid AirPlay conflict)
    port = int(os.environ.get('PORT', 5001))
    host = os.environ.get('HOST', '127.0.0.1')
    
    print(f"\n{'='*60}")
    print(f"🚀 AI SQA Platform Starting...")
    print(f"{'='*60}")
    print(f"📍 Server: http://{host}:{port}")
    print(f"🔐 Default Login: admin / admin123")
    print(f"{'='*60}\n")
    
    app.run(debug=True, host=host, port=port)
