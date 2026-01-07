# 📋 Project Requirements - AI-Driven SQA Platform

## 🖥️ System Requirements

### Operating System
- ✅ **macOS** (tested on macOS 14+)
- ✅ **Linux** (Ubuntu 18.04+)
- ✅ **Windows** (Windows 10+)

### Python Version
- **Python 3.7 or higher** (recommended: Python 3.8+)
- Check your Python version:
  ```bash
  python3 --version
  ```

### System Tools
- **pip** (Python package manager) - usually comes with Python
- **Git** (optional, for version control)

---

## 📦 Python Dependencies

### Core Dependencies (requirements.txt)

```txt
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
reportlab==4.0.7
Werkzeug==2.3.7
```

### Package Details

| Package | Version | Purpose |
|---------|---------|---------|
| **Flask** | 2.3.3 | Web framework for the application |
| **Flask-SQLAlchemy** | 3.0.5 | ORM for database operations |
| **reportlab** | 4.0.7 | PDF report generation |
| **Werkzeug** | 2.3.7 | Password hashing and utilities |

### External Dependencies (via CDN, no installation needed)
- **Bootstrap 5.3.0** - UI framework (loaded from CDN)
- **Bootstrap Icons 1.10.0** - Icon library (loaded from CDN)

---

## 📝 Installation Requirements

### 1. Python Environment
```bash
# Check if Python is installed
python3 --version

# Should show: Python 3.7.x or higher
```

### 2. Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
# Make sure you're in the project directory
cd "/Users/abhisheksingh/Downloads/Ai SQA platform"

# Install all dependencies
pip install -r requirements.txt
```

---

## 🔧 Runtime Requirements

### Database
- **SQLite** (included with Python)
- Database file: `instance/sqa.db` (auto-created on first run)

### Port Configuration
- **Default Port:** 5001 (configurable)
- Port can be changed via environment variable:
  ```bash
  PORT=8080 python web_app.py
  ```

### Environment Variables (Optional)
- `PORT` - Server port (default: 5001)
- `HOST` - Server host (default: 127.0.0.1)
- `SECRET_KEY` - Flask session secret key (default: dev key)

---

## ✅ Quick Installation Checklist

- [ ] Python 3.7+ installed
- [ ] Virtual environment created (`python3 -m venv venv`)
- [ ] Virtual environment activated (`source venv/bin/activate`)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (auto-created on first run)
- [ ] Default user created (auto-created on first run)

---

## 🚀 Quick Start Commands

### Option 1: Using Setup Script
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual Setup
```bash
# 1. Navigate to project
cd "/Users/abhisheksingh/Downloads/Ai SQA platform"

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies (if not already installed)
pip install -r requirements.txt

# 4. Run the application
python web_app.py
```

### Option 3: Using Quick Start Script
```bash
./start_server.sh
```

---

## 📋 Default Credentials

- **Username:** `admin`
- **Password:** `admin123`

**Note:** Default user is automatically created on first run.

---

## 🌐 Browser Requirements

- **Chrome** (recommended)
- **Firefox**
- **Safari**
- **Edge**

**Minimum:** Any modern browser with JavaScript enabled

---

## 📊 Disk Space Requirements

- **Minimum:** ~50 MB
- **Recommended:** ~100 MB (for database growth)

---

## 🔍 Verification Steps

### Check if everything is installed correctly:

```bash
# 1. Check Python version
python3 --version

# 2. Check if packages are installed
pip list | grep -i flask
pip list | grep -i sqlalchemy
pip list | grep -i reportlab
pip list | grep -i werkzeug

# 3. Test imports
python3 -c "import flask; import flask_sqlalchemy; import reportlab; print('All imports successful!')"
```

---

## ❗ Troubleshooting

### If you get "ModuleNotFoundError":
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### If port is already in use:
```bash
# Use a different port
PORT=8080 python web_app.py
```

### If database errors occur:
```bash
# Delete and recreate database (data will be lost)
rm instance/sqa.db
python web_app.py  # Will auto-create new database
```

---

## 📦 Complete Dependency Tree

```
AI SQA Platform
├── Flask (2.3.3)
│   ├── Werkzeug (2.3.7)
│   ├── Jinja2
│   ├── MarkupSafe
│   ├── ItsDangerous
│   └── Click
├── Flask-SQLAlchemy (3.0.5)
│   └── SQLAlchemy (2.0.45)
├── reportlab (4.0.7)
│   └── Pillow (for image support)
└── Werkzeug (2.3.7)
```

---

## 🎯 Minimum Viable Requirements

**Absolute minimum to run:**
- Python 3.7+
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- reportlab 4.0.7
- Werkzeug 2.3.7

**Everything else is optional or handled automatically.**

---

## 📝 Notes

- ✅ **No external APIs required** - Works 100% offline
- ✅ **No database setup needed** - SQLite auto-creates database
- ✅ **No configuration files needed** - Uses sensible defaults
- ✅ **No root/admin access required** - Runs in user space

---

**Last Updated:** 2024  
**Project:** AI-Driven SQA Platform
