from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from qa_analytics_dashboard.metrics import calculate_metrics
from models import TestRun
import os

def generate_report():
    """
    Generate a PDF report with metrics and recent test runs.
    Requires Flask app context (should be called from within a route).
    """
    metrics = calculate_metrics()
    # Query will work because this is called from within app context
    recent_runs = TestRun.query.order_by(TestRun.run_at.desc()).limit(10).all()

    report_path = 'static/report.pdf'
    os.makedirs('static', exist_ok=True)
    c = canvas.Canvas(report_path, pagesize=letter)

    c.drawString(100, 750, "QA Analytics Report")
    c.drawString(100, 730, f"Total Runs: {metrics['total_runs']}")
    c.drawString(100, 710, f"Passed: {metrics['passed_runs']}")
    c.drawString(100, 690, f"Failed: {metrics['failed_runs']}")
    c.drawString(100, 670, f"Pass Rate: {metrics['pass_rate']}%")
    c.drawString(100, 650, f"Avg Execution Time: {metrics['avg_execution_time']}s")

    y = 620
    c.drawString(100, y, "Recent Test Runs:")
    y -= 20
    for run in recent_runs:
        c.drawString(100, y, f"Run {run.id}: {run.status} at {run.run_at}")
        y -= 20
        if y < 100:
            c.showPage()
            y = 750

    c.save()
    return report_path
