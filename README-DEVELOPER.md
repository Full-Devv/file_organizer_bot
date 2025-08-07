# File Organizer Bot - Developer Guide

![Developer Guide](web\assests\dev-banner.png)

**Complete technical documentation for developers contributing to or extending File Organizer Bot.**

---

## 🏗️ Architecture Overview

File Organizer Bot is built with a modern, modular architecture using Python backend and web frontend technologies.

### 🎯 Design Principles

- **Separation of Concerns**: Clear boundaries between modules
- **Cross-platform Compatibility**: Works on Windows, macOS, Linux
- **Modern UI/UX**: Web-based interface using modern standards
- **Extensibility**: Plugin-friendly architecture
- **Performance**: Efficient file operations and minimal resource usage
- **Safety First**: Multiple layers of data protection

### 📊 Technology Stack

#### Backend
- **Python 3.9+**: Core application logic
- **Eel**: Python-to-web bridge for UI communication
- **Watchdog**: Cross-platform file system monitoring
- **Pathlib**: Modern path handling
- **ConfigParser**: Configuration management
- **Threading**: Background processing

#### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with custom properties
- **Vanilla JavaScript**: No framework dependencies
- **Font Awesome**: Icon system
- **Web APIs**: File system access, local storage alternatives

#### Development Tools
- **Git**: Version control
- **Python Virtual Environments**: Dependency isolation
- **Black**: Code formatting
- **Pytest**: Testing framework

---

## 📁 Project Structure

```
file_organizer_bot/
├── main_eel.py                 # Main application entry point
├── config/
│   ├── settings.ini            # User configuration
│   └── rules.json             # Organization rules
├── core/
│   ├── __init__.py
│   ├── file_scanner.py        # File discovery and analysis
│   └── organizer.py           # File organization logic
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging system
│   └── config_manager.py      # Configuration handling
├── web/                       # Frontend assets
│   ├── index.html            # Main UI
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   └── app.js            # Frontend logic
│   └── assets/
│       └── icons/            # UI icons
├── logs/
│   └── organizer.log         # Application logs
├── tests/                     # Test suite
│   ├── test_scanner.py
│   ├── test_config.py
│   └── test_organizer.py
├── docs/                      # Documentation
│   ├── api.md
│   └── deployment.md
├── requirements.txt           # Python dependencies
├── README-USER.md            # User documentation
├── README-DEVELOPER.md       # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

---

## 🚀 Development Setup

### Prerequisites

- **Python 3.9+** (3.11+ recommended)
- **Git** for version control
- **Code Editor** (VS Code, PyCharm, etc.)
- **Modern Browser** (Chrome, Firefox, Safari, Edge)

### Local Development

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Development Dependencies**
   ```bash
   pip install pytest black flake8 mypy
   ```

5. **Run in Development Mode**
   ```bash
   python main_eel.py
   ```

### Development vs Production

#### Development Mode
- **Hot Reload**: Eel supports automatic reloading
- **Debug Logging**: Verbose output for troubleshooting
- **Dev Tools**: Browser developer tools accessible
- **Error Handling**: Detailed error messages

#### Production Mode
- **Optimized Assets**: Minified CSS/JS (future enhancement)
- **Error Handling**: User-friendly error messages
- **Performance**: Optimized for speed and resource usage
- **Logging**: Production-level logging

---

## 🧩 Core Components

### 1. File Scanner (`core/file_scanner.py`)

**Purpose**: Discovers, analyzes, and categorizes files for organization.

#### Key Classes

```python
class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}
        self.stats = {...}
    
    def scan_directories(self) -> Dict
    def _detect_duplicates(self)
    def create_organization_plan(self) -> Dict
    def execute_organization_plan(self, dry_run: bool = False) -> Dict
```

#### Core Methods

**`scan_directories()`**
- Recursively scans monitored directories
- Filters files based on safety rules
- Calculates file hashes for duplicate detection
- Returns comprehensive statistics

**`_detect_duplicates()`**
- Groups files by MD5 hash
- Implements intelligent "best file" selection
- Calculates space savings potential
- Marks files for duplicate handling

**`create_organization_plan()`**
- Applies file type rules and name patterns
- Resolves destination paths
- Handles edge cases and conflicts
- Returns organized plan structure

**`execute_organization_plan()`**
- Performs actual file movements
- Creates destination directories
- Handles naming conflicts
- Provides detailed operation logging

#### Extension Points

```python
# Custom file analysis
def _analyze_file_content(self, file_path: Path) -> Dict:
    """Override to add custom file analysis"""
    pass

# Custom duplicate detection
def _is_duplicate(self, file1: Dict, file2: Dict) -> bool:
    """Override for custom duplicate logic"""
    pass
```

### 2. Configuration Manager (`utils/config_manager.py`)

**Purpose**: Handles all application configuration and user settings.

#### Key Features

- **INI Format**: Human-readable configuration files
- **JSON Rules**: Flexible organization rule storage
- **Auto-creation**: Generates defaults on first run
- **Validation**: Ensures configuration integrity
- **Cross-platform**: Handles path differences

#### Configuration Sections

```ini
[GENERAL]
auto_organize = True
check_interval_minutes = 5
run_on_startup = False

[DIRECTORIES]
downloads_folder = /Users/username/Downloads
desktop_folder = /Users/username/Desktop
documents_folder = /Users/username/Documents

[ORGANIZATION]
handle_duplicates = move_to_folder
max_file_size_mb = 1000
min_file_age_hours = 1

[SAFETY]
backup_before_move = True
exclude_system_files = True
confirm_large_operations = True
```

#### Rules Schema

```json
{
  "file_type_rules": {
    "Documents": {
      "extensions": [".pdf", ".doc", ".docx"],
      "destination": "Documents/Files"
    }
  },
  "name_pattern_rules": {
    "Screenshots": {
      "patterns": ["screenshot", "screen shot"],
      "destination": "Pictures/Screenshots"
    }
  },
  "special_folders": {
    "create_unsure_folder": true,
    "unsure_folder_name": "Needs_Review"
  }
}
```

### 3. Logger (`utils/logger.py`)

**Purpose**: Comprehensive logging system for debugging and audit trails.

#### Features

- **Dual Output**: Console and file logging
- **Structured Logging**: JSON-compatible log entries
- **File Operations**: Special logging for file movements
- **Session Tracking**: Startup/shutdown logging
- **Cross-platform**: UTF-8 encoding for international filenames

#### Usage Examples

```python
from utils.logger import bot_logger

# Basic logging
bot_logger.info("Starting file scan")
bot_logger.error("Failed to access directory")
bot_logger.warning("Large file skipped")

# File operation logging
bot_logger.log_file_operation("MOVE", source_path, destination_path)

# Session logging
bot_logger.log_startup()
bot_logger.log_shutdown()
```

### 4. Web Interface (`web/`)

**Purpose**: Modern, responsive web-based user interface.

#### Architecture

- **SPA Design**: Single-page application with dynamic updates
- **Component-based**: Modular JavaScript classes
- **State Management**: Centralized application state
- **Real-time Updates**: WebSocket-like communication via Eel

#### Key JavaScript Classes

```javascript
class FileOrganizerApp {
    constructor() {
        this.currentStats = {...}
        this.init()
    }
    
    // Core operations
    async organizeFiles()
    async scanDirectories()
    
    // Settings management
    async loadSettings()
    async saveSettings()
    
    // UI updates
    updateStatus()
    updateStats()
    addLogEntry(type, message)
}
```

#### CSS Architecture

- **CSS Custom Properties**: Consistent theming system
- **Responsive Design**: Mobile-first approach
- **Component Styling**: Modular CSS organization
- **Animation System**: Smooth transitions and effects

```css
:root {
    /* Color system */
    --primary-color: #667eea;
    --bg-primary: #0f0f23;
    
    /* Typography */
    --font-family: 'Segoe UI', sans-serif;
    
    /* Spacing */
    --spacing-md: 1rem;
}
```

---

## 🔌 API Reference

### Eel-exposed Functions

File Organizer Bot uses Eel to expose Python functions to the web frontend.

#### Core Operations

```python
@eel.expose
def organize_files() -> Dict:
    """
    Organize files based on current rules and settings.
    
    Returns:
        Dict containing operation results:
        - files_moved: int
        - duplicates_handled: int
        - space_saved: int (bytes)
        - error: str (if any)
    """

@eel.expose
def scan_directories() -> Dict:
    """
    Scan monitored directories without organizing.
    
    Returns:
        Dict containing scan results:
        - stats: Dict with file counts
        - summary: Dict with breakdown by type
    """
```

#### Configuration

```python
@eel.expose
def get_settings() -> Dict:
    """Get all current configuration settings."""

@eel.expose
def save_settings(settings: Dict) -> Dict:
    """
    Save configuration settings.
    
    Args:
        settings: Dict with configuration sections
        
    Returns:
        Dict with success status and any errors
    """

@eel.expose
def get_monitored_directories() -> List[Dict]:
    """
    Get list of monitored directories with metadata.
    
    Returns:
        List of directory objects with:
        - path: str
        - exists: bool
        - file_count: int
    """
```

#### Custom Rules

```python
@eel.expose
def save_custom_rule(category: str, rule: Dict) -> Dict:
    """
    Save a custom organization rule.
    
    Args:
        category: Rule category name
        rule: Dict with extensions and destination
        
    Returns:
        Dict with success status
    """

@eel.expose
def delete_custom_rule(category: str) -> Dict:
    """Delete a custom organization rule."""
```

### Frontend API

#### JavaScript to Python Communication

```javascript
// Call Python function from JavaScript
const result = await eel.organize_files()();

// Handle results
if (result.error) {
    console.error('Organization failed:', result.error);
} else {
    console.log(`Organized ${result.files_moved} files`);
}
```

#### State Management

```javascript
class FileOrganizerApp {
    // Update application state
    updateStats() {
        this.currentStats.totalFiles = newCount;
        this.renderStats();
    }
    
    // Add log entries
    addLogEntry(type, message) {
        const timestamp = new Date().toLocaleTimeString();
        const entry = { timestamp, type, message };
        this.logEntries.unshift(entry);
        this.renderLog();
    }
}
```

---

## 🧪 Testing

### Test Structure

```
tests/
├── unit/
│   ├── test_file_scanner.py
│   ├── test_config_manager.py
│   └── test_logger.py
├── integration/
│   ├── test_organization_flow.py
│   └── test_settings_management.py
├── fixtures/
│   ├── sample_files/
│   └── test_configs/
└── conftest.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=core --cov=utils

# Run specific test file
pytest tests/unit/test_file_scanner.py

# Run with verbose output
pytest -v

# Run integration tests only
pytest tests/integration/
```

### Test Examples

#### Unit Tests

```python
# test_file_scanner.py
import pytest
from core.file_scanner import FileScanner
from pathlib import Path

class TestFileScanner:
    def setup_method(self):
        self.scanner = FileScanner()
    
    def test_scan_empty_directory(self, tmp_path):
        """Test scanning an empty directory."""
        result = self.scanner._scan_directory(tmp_path)
        assert result['files_found'] == 0
    
    def test_duplicate_detection(self, sample_files):
        """Test duplicate file detection."""
        # Create test files with same content
        file1 = sample_files / "test1.txt"
        file2 = sample_files / "test2.txt"
        content = "identical content"
        
        file1.write_text(content)
        file2.write_text(content)
        
        self.scanner.scanned_files = [
            self.scanner._get_file_info(file1),
            self.scanner._get_file_info(file2)
        ]
        
        self.scanner._detect_duplicates()
        assert len(self.scanner.duplicates) == 1
```

#### Integration Tests

```python
# test_organization_flow.py
import pytest
from pathlib import Path
from main_eel import bot

class TestOrganizationFlow:
    def test_full_organization_cycle(self, tmp_path):
        """Test complete organization workflow."""
        # Setup test environment
        test_dir = tmp_path / "test_files"
        test_dir.mkdir()
        
        # Create test files
        (test_dir / "document.pdf").write_text("PDF content")
        (test_dir / "image.jpg").write_bytes(b"JPG content")
        
        # Configure scanner to use test directory
        # ... configuration setup ...
        
        # Run organization
        result = bot.organize_now()
        
        # Verify results
        assert result['files_moved'] == 2
        assert not (test_dir / "document.pdf").exists()
        assert (tmp_path / "Documents" / "Files" / "document.pdf").exists()
```

### Test Fixtures

```python
# conftest.py
import pytest
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def sample_files():
    """Create temporary directory with sample files."""
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create various file types
    (temp_dir / "document.pdf").write_text("PDF content")
    (temp_dir / "image.jpg").write_bytes(b"JPG data")
    (temp_dir / "archive.zip").write_bytes(b"ZIP data")
    
    yield temp_dir
    
    # Cleanup
    shutil.rmtree(temp_dir)

@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'GENERAL': {
            'auto_organize': 'True',
            'check_interval_minutes': '5'
        },
        'ORGANIZATION': {
            'max_file_size_mb': '1000'
        }
    }
```

---

## 🎨 Frontend Development

### Component Architecture

The frontend follows a component-based architecture using vanilla JavaScript.

#### Core Components

```javascript
// Main application class
class FileOrganizerApp {
    // Component lifecycle
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    // Event handling
    bindEvents() {
        document.getElementById('organize-btn')
            .addEventListener('click', () => this.organizeFiles());
    }
}

// Modal management
class ModalManager {
    show(modalId) {
        document.getElementById(modalId).classList.add('show');
    }
    
    hide(modalId) {
        document.getElementById(modalId).classList.remove('show');
    }
}

// Settings management
class SettingsManager {
    async load() {
        const settings = await eel.get_settings()();
        this.populateForm(settings);
    }
    
    async save(formData) {
        const result = await eel.save_settings(formData)();
        return result.success;
    }
}
```

#### State Management Pattern

```javascript
// Centralized state management
const AppState = {
    data: {
        stats: { filesOrganized: 0, spaceSaved: 0 },
        status: { running: false, autoOrganize: false },
        directories: []
    },
    
    update(path, value) {
        // Update nested state
        this.setNestedProperty(this.data, path, value);
        this.notify(path, value);
    },
    
    subscribe(path, callback) {
        // Subscribe to state changes
        if (!this.subscribers[path]) {
            this.subscribers[path] = [];
        }
        this.subscribers[path].push(callback);
    }
};
```

### CSS Architecture

#### Design System

```css
/* Design tokens */
:root {
    /* Colors - Primary Palette */
    --primary-color: #667eea;
    --primary-dark: #5a67d8;
    --secondary-color: #764ba2;
    --accent-color: #f093fb;
    
    /* Colors - Semantic */
    --success-color: #48bb78;
    --warning-color: #ed8936;
    --error-color: #f56565;
    --info-color: #4299e1;
    
    /* Typography Scale */
    --font-size-xs: 0.75rem;    /* 12px */
    --font-size-sm: 0.875rem;   /* 14px */
    --font-size-base: 1rem;     /* 16px */
    --font-size-lg: 1.125rem;   /* 18px */
    --font-size-xl: 1.25rem;    /* 20px */
    --font-size-2xl: 1.5rem;    /* 24px */
    
    /* Spacing Scale */
    --spacing-xs: 0.25rem;   /* 4px */
    --spacing-sm: 0.5rem;    /* 8px */
    --spacing-md: 1rem;      /* 16px */
    --spacing-lg: 1.5rem;    /* 24px */
    --spacing-xl: 2rem;      /* 32px */
    --spacing-2xl: 3rem;     /* 48px */
    
    /* Border Radius */
    --radius-sm: 0.375rem;   /* 6px */
    --radius-md: 0.5rem;     /* 8px */
    --radius-lg: 0.75rem;    /* 12px */
    --radius-xl: 1rem;       /* 16px */
}
```

#### Component Styling

```css
/* Card component */
.card {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow-lg);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    box-shadow: var(--shadow-xl);
    transform: translateY(-2px);
}

/* Button system */
.btn {
    display: inline-flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: var(--spacing-md) var(--spacing-lg);
    border: none;
    border-radius: var(--radius-md);
    font-size: var(--font-size-base);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    box-shadow: var(--shadow-md);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}
```

#### Animation System

```css
/* Loading animations */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

@keyframes shimmer {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

@keyframes ripple-animation {
    to {
        transform: scale(4);
        opacity: 0;
    }
}

/* Progress bar animations */
.progress-fill {
    position: relative;
    transition: width 0.5s ease;
}

.progress-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    animation: shimmer 2s infinite;
}
```

---

## 🔧 Configuration & Deployment

### Environment Configuration

#### Development Environment

```python
# dev_config.py
import os

class DevelopmentConfig:
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    EEL_PORT = 8000
    EEL_HOST = 'localhost'
    AUTO_RELOAD = True
    
    # File scanning settings
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB in dev
    SCAN_INTERVAL = 30  # 30 seconds in dev
    
    # Safety settings
    DRY_RUN_MODE = True
    CONFIRM_OPERATIONS = True
```

#### Production Environment

```python
# prod_config.py
class ProductionConfig:
    DEBUG = False
    LOG_LEVEL = 'INFO'
    EEL_PORT = 0  # Random available port
    EEL_HOST = '127.0.0.1'
    AUTO_RELOAD = False
    
    # File scanning settings
    MAX_FILE_SIZE = 1000 * 1024 * 1024  # 1GB in production
    SCAN_INTERVAL = 300  # 5 minutes in production
    
    # Safety settings
    DRY_RUN_MODE = False
    CONFIRM_OPERATIONS = True
```

### Build & Distribution

#### Creating Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed --name "FileOrganizerBot" main_eel.py

# Include web assets
pyinstaller --onefile --windowed --add-data "web;web" main_eel.py

# Advanced options
pyinstaller --onefile \
    --windowed \
    --name "FileOrganizerBot" \
    --icon "assets/icon.ico" \
    --add-data "web;web" \
    --add-data "config;config" \
    --hidden-import "watchdog.observers" \
    main_eel.py
```

#### Distribution Package Structure

```
FileOrganizerBot-v1.0.0/
├── FileOrganizerBot.exe       # Main executable
├── web/                       # Web assets
├── config/                    # Default configurations
├── docs/                      # Documentation
├── README.md                  # User guide
├── LICENSE                    # License file
└── installer/                 # Installation scripts
    ├── install.bat           # Windows installer
    ├── install.sh            # Unix installer
    └── uninstall.bat         # Windows uninstaller
```

### Docker Deployment

#### Dockerfile

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 organizer
USER organizer

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000 || exit 1

# Start application
CMD ["python", "main_eel.py"]
```

#### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  file-organizer:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
      - ./config:/app/config
      - ./logs:/app/logs
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
    restart: unless-stopped
    
  # Optional: Add monitoring
  monitoring:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
```

---

## 🔄 Contributing Guidelines

### Development Workflow

#### Git Workflow

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/file-organizer-bot.git
cd file-organizer-bot

# 2. Create feature branch
git checkout -b feature/new-feature-name

# 3. Make changes and commit
git add .
git commit -m "feat: add new feature description"

# 4. Push and create PR
git push origin feature/new-feature-name
```

#### Commit Message Convention

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance tasks

**Examples:**
```
feat(scanner): add duplicate detection algorithm
fix(ui): resolve modal close button issue
docs(readme): update installation instructions
style(css): improve button hover animations
refactor(config): simplify settings management
test(scanner): add unit tests for file filtering
chore(deps): update dependencies to latest versions
```

### Code Standards

#### Python Style Guide

```python
# Follow PEP 8 with these specifics:

# Imports
from pathlib import Path
from typing import Dict, List, Optional
import logging

# Class definitions
class FileScanner:
    """File scanning and analysis system.
    
    This class handles discovery, analysis, and categorization
    of files for organization purposes.
    """
    
    def __init__(self) -> None:
        self.scanned_files: List[Dict] = []
        self.logger = logging.getLogger(__name__)
    
    def scan_directories(self, directories: List[Path]) -> Dict:
        """Scan directories for files to organize.
        
        Args:
            directories: List of directory paths to scan
            
        Returns:
            Dictionary containing scan statistics and results
            
        Raises:
            PermissionError: If directory access is denied
            FileNotFoundError: If directory doesn't exist
        """
        pass

# Constants
MAX_FILE_SIZE_MB = 1000
DEFAULT_SCAN_INTERVAL = 300
SUPPORTED_EXTENSIONS = {'.pdf', '.doc', '.docx'}

# Type hints
def process_file(file_path: Path) -> Optional[Dict]:
    """Process a single file and return metadata."""
    pass
```

#### JavaScript Style Guide

```javascript
// Use modern ES6+ features

// Class definitions
class FileOrganizerApp {
    constructor() {
        this.state = {
            isScanning: false,
            totalFiles: 0,
            organizedFiles: 0
        };
        
        this.init();
    }
    
    /**
     * Initialize the application
     * Sets up event listeners and loads initial data
     */
    async init() {
        try {
            await this.loadConfiguration();
            this.bindEvents();
            this.startStatusPolling();
        } catch (error) {
            console.error('Failed to initialize app:', error);
        }
    }
    
    /**
     * Organize files based on current rules
     * @returns {Promise<Object>} Organization results
     */
    async organizeFiles() {
        if (this.state.isScanning) {
            throw new Error('Cannot organize while scanning');
        }
        
        this.state.isScanning = true;
        
        try {
            const result = await eel.organize_files()();
            this.updateStats(result);
            return result;
        } finally {
            this.state.isScanning = false;
        }
    }
}

// Constants
const CONFIG = {
    POLL_INTERVAL: 5000,
    MAX_LOG_ENTRIES: 100,
    ANIMATION_DURATION: 300
};

// Utility functions
const formatFileSize = (bytes) => {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;
    
    while (size >= 1024 && unitIndex < units.length - 1) {
        size /= 1024;
        unitIndex++;
    }
    
    return `${size.toFixed(1)} ${units[unitIndex]}`;
};
```

#### CSS Naming Convention

```css
/* BEM methodology */

/* Block */
.card { }

/* Element */
.card__header { }
.card__content { }
.card__footer { }

/* Modifier */
.card--large { }
.card--highlighted { }
.card__header--centered { }

/* State */
.card.is-loading { }
.card.is-active { }
.card.is-disabled { }

/* Utility classes */
.u-margin-bottom-lg { }
.u-text-center { }
.u-hidden { }
```

### Testing Requirements

#### Test Coverage

- **Minimum 80% code coverage** for new features
- **Unit tests** for all core functionality
- **Integration tests** for critical workflows
- **E2E tests** for user-facing features

#### Test Categories

```python
# Unit tests - Fast, isolated
def test_file_hash_calculation():
    """Test MD5 hash calculation accuracy."""
    pass

# Integration tests - Multiple components
def test_scan_and_organize_workflow():
    """Test complete scan-to-organize workflow."""
    pass

# Performance tests - Speed and memory
def test_large_directory_scan_performance():
    """Test scanning performance with 10k+ files."""
    pass

# Security tests - Safety and permissions
def test_system_file_exclusion():
    """Test that system files are never touched."""
    pass
```

### Documentation Requirements

#### Code Documentation

```python
def organize_files(directories: List[Path], 
                  rules: Dict, 
                  dry_run: bool = False) -> Dict:
    """Organize files according to specified rules.
    
    This function scans the provided directories and organizes files
    based on the given rules. It can run in dry-run mode for testing.
    
    Args:
        directories: List of directory paths to scan
        rules: Dictionary containing organization rules
        dry_run: If True, only simulate organization without moving files
        
    Returns:
        Dictionary containing:
            - files_moved: Number of files organized
            - files_skipped: Number of files skipped
            - errors: List of any errors encountered
            - space_saved: Bytes of space saved from duplicate handling
            
    Raises:
        ValueError: If directories list is empty
        PermissionError: If insufficient permissions for file operations
        
    Example:
        >>> rules = {"Documents": {"extensions": [".pdf"]}}
        >>> result = organize_files([Path("/Downloads")], rules, dry_run=True)
        >>> print(f"Would move {result['files_moved']} files")
    """
    pass
```

#### API Documentation

Use OpenAPI/Swagger format for API endpoints:

```yaml
# api-docs.yaml
openapi: 3.0.0
info:
  title: File Organizer Bot API
  version: 1.0.0
  description: Internal API for file organization operations

paths:
  /api/organize:
    post:
      summary: Organize files
      description: Organize files based on current rules and settings
      responses:
        '200':
          description: Organization completed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  files_moved:
                    type: integer
                    description: Number of files organized
                  space_saved:
                    type: integer
                    description: Bytes of space saved
```

---

## 🐛 Debugging & Troubleshooting

### Development Debugging

#### Python Debugging

```python
# Debug logging
import logging

# Enable debug mode
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Debug specific components
logger.debug(f"Scanning directory: {directory}")
logger.debug(f"Found {len(files)} files")
logger.debug(f"Organization plan: {plan}")

# Performance debugging
import time
import cProfile

def profile_function():
    start_time = time.time()
    # ... function code ...
    end_time = time.time()
    logger.info(f"Function took {end_time - start_time:.2f} seconds")

# Memory debugging
import tracemalloc

tracemalloc.start()
# ... code to profile ...
current, peak = tracemalloc.get_traced_memory()
print(f"Current memory usage: {current / 1024 / 1024:.1f} MB")
print(f"Peak memory usage: {peak / 1024 / 1024:.1f} MB")
tracemalloc.stop()
```

#### Frontend Debugging

```javascript
// Enable verbose logging
const DEBUG = true;

const logger = {
    debug: (...args) => DEBUG && console.log('[DEBUG]', ...args),
    info: (...args) => console.log('[INFO]', ...args),
    warn: (...args) => console.warn('[WARN]', ...args),
    error: (...args) => console.error('[ERROR]', ...args)
};

// Debug Eel communication
eel.set_host('ws://localhost:8000');

// Monitor all Eel calls
const originalEel = window.eel;
window.eel = new Proxy(originalEel, {
    get(target, prop) {
        if (typeof target[prop] === 'function') {
            return (...args) => {
                logger.debug(`Calling eel.${prop}`, args);
                const result = target[prop](...args);
                if (result instanceof Promise) {
                    return result.then(res => {
                        logger.debug(`eel.${prop} result:`, res);
                        return res;
                    });
                }
                return result;
            };
        }
        return target[prop];
    }
});
```

### Common Issues & Solutions

#### Performance Issues

**Issue**: Slow file scanning
```python
# Solution: Implement caching and batch processing
class OptimizedFileScanner:
    def __init__(self):
        self.file_cache = {}
        self.batch_size = 100
    
    def scan_with_cache(self, directory):
        cache_key = f"{directory}:{directory.stat().st_mtime}"
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        # Batch process files
        files = list(directory.iterdir())
        for i in range(0, len(files), self.batch_size):
            batch = files[i:i + self.batch_size]
            self.process_batch(batch)
```

**Issue**: Memory usage with large directories
```python
# Solution: Use generators and streaming
def scan_large_directory(directory):
    """Scan directory using generator to reduce memory usage."""
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            yield process_file(file_path)
            # Process one file at a time instead of loading all into memory
```

#### UI Responsiveness

**Issue**: UI freezing during operations
```javascript
// Solution: Use Web Workers for heavy operations
class WorkerManager {
    async organizeFiles() {
        return new Promise((resolve, reject) => {
            const worker = new Worker('js/organizer-worker.js');
            
            worker.postMessage({ command: 'organize' });
            
            worker.onmessage = (event) => {
                const { type, data } = event.data;
                
                if (type === 'progress') {
                    this.updateProgress(data.progress);
                } else if (type === 'complete') {
                    worker.terminate();
                    resolve(data);
                } else if (type === 'error') {
                    worker.terminate();
                    reject(new Error(data.message));
                }
            };
        });
    }
}
```

#### Cross-platform Issues

**Issue**: Path handling differences
```python
# Solution: Always use pathlib
from pathlib import Path
import os

def normalize_path(path_str):
    """Normalize path for cross-platform compatibility."""
    path = Path(path_str)
    
    # Handle Windows drive letters
    if os.name == 'nt' and len(str(path)) > 1 and str(path)[1] == ':':
        return path.resolve()
    
    # Handle Unix-style paths
    return path.expanduser().resolve()
```

### Monitoring & Metrics

#### Application Metrics

```python
# metrics.py
import time
from collections import defaultdict, deque
from typing import Dict, List

class MetricsCollector:
    def __init__(self):
        self.counters = defaultdict(int)
        self.timers = defaultdict(list)
        self.gauges = {}
    
    def increment(self, metric: str, value: int = 1):
        """Increment a counter metric."""
        self.counters[metric] += value
    
    def time_operation(self, metric: str):
        """Context manager for timing operations."""
        return TimerContext(self, metric)
    
    def set_gauge(self, metric: str, value: float):
        """Set a gauge metric value."""
        self.gauges[metric] = value
    
    def get_metrics(self) -> Dict:
        """Get all current metrics."""
        return {
            'counters': dict(self.counters),
            'timers': {k: {
                'count': len(v),
                'avg': sum(v) / len(v) if v else 0,
                'min': min(v) if v else 0,
                'max': max(v) if v else 0
            } for k, v in self.timers.items()},
            'gauges': self.gauges.copy()
        }

class TimerContext:
    def __init__(self, collector: MetricsCollector, metric: str):
        self.collector = collector
        self.metric = metric
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start_time
        self.collector.timers[self.metric].append(duration)

# Usage
metrics = MetricsCollector()

def scan_directories():
    with metrics.time_operation('scan_duration'):
        # ... scanning logic ...
        metrics.increment('files_scanned', files_found)
        metrics.set_gauge('scan_progress', progress_percentage)
```

#### Health Checks

```python
# health.py
from typing import Dict, List
import psutil
import time

class HealthChecker:
    def __init__(self):
        self.checks = []
        self.last_check = 0
        self.check_interval = 30  # seconds
    
    def add_check(self, name: str, check_func):
        """Add a health check function."""
        self.checks.append((name, check_func))
    
    def run_checks(self) -> Dict:
        """Run all health checks."""
        now = time.time()
        if now - self.last_check < self.check_interval:
            return self.cached_results
        
        results = {}
        overall_healthy = True
        
        for name, check_func in self.checks:
            try:
                result = check_func()
                results[name] = {
                    'status': 'healthy' if result else 'unhealthy',
                    'timestamp': now
                }
                if not result:
                    overall_healthy = False
            except Exception as e:
                results[name] = {
                    'status': 'error',
                    'error': str(e),
                    'timestamp': now
                }
                overall_healthy = False
        
        results['overall'] = {
            'status': 'healthy' if overall_healthy else 'unhealthy',
            'timestamp': now
        }
        
        self.cached_results = results
        self.last_check = now
        return results

# Health check functions
def check_disk_space():
    """Check if sufficient disk space is available."""
    usage = psutil.disk_usage('/')
    free_percent = (usage.free / usage.total) * 100
    return free_percent > 10  # At least 10% free space

def check_memory_usage():
    """Check if memory usage is reasonable."""
    memory = psutil.virtual_memory()
    return memory.percent < 90  # Less than 90% memory usage

def check_file_permissions():
    """Check if we can access monitored directories."""
    from utils.config_manager import config_manager
    directories = config_manager.get_directories_to_monitor()
    
    for directory in directories:
        if not directory.exists():
            return False
        if not os.access(directory, os.R_OK | os.W_OK):
            return False
    
    return True

# Setup health checker
health_checker = HealthChecker()
health_checker.add_check('disk_space', check_disk_space)
health_checker.add_check('memory_usage', check_memory_usage)
health_checker.add_check('file_permissions', check_file_permissions)
```

---

## 🚀 Performance Optimization

### Backend Optimization

#### File I/O Optimization

```python
import asyncio
import aiofiles
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

class AsyncFileScanner:
    def __init__(self, max_workers=4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def scan_directory_async(self, directory: Path):
        """Asynchronously scan directory for better performance."""
        loop = asyncio.get_event_loop()
        
        # Get file list in thread pool to avoid blocking
        files = await loop.run_in_executor(
            self.executor, 
            lambda: list(directory.rglob('*'))
        )
        
        # Process files concurrently
        tasks = []
        for file_path in files:
            if file_path.is_file():
                task = self.process_file_async(file_path)
                tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in results if not isinstance(r, Exception)]
    
    async def process_file_async(self, file_path: Path):
        """Process file asynchronously."""
        loop = asyncio.get_event_loop()
        
        # Get file stats in thread pool
        stats = await loop.run_in_executor(
            self.executor,
            lambda: file_path.stat()
        )
        
        # Calculate hash for small files only
        if stats.st_size < 10 * 1024 * 1024:  # 10MB
            file_hash = await self.calculate_hash_async(file_path)
        else:
            file_hash = None
        
        return {
            'path': file_path,
            'size': stats.st_size,
            'modified': stats.st_mtime,
            'hash': file_hash
        }
    
    async def calculate_hash_async(self, file_path: Path):
        """Calculate file hash asynchronously."""
        import hashlib
        
        hash_md5 = hashlib.md5()
        
        async with aiofiles.open(file_path, 'rb') as f:
            while chunk := await f.read(8192):
                hash_md5.update(chunk)
        
        return hash_md5.hexdigest()
```

#### Memory Management

```python
import gc
import weakref
from typing import Iterator

class MemoryEfficientScanner:
    def __init__(self):
        self.file_cache = weakref.WeakValueDictionary()
    
    def scan_with_memory_management(self, directory: Path) -> Iterator[Dict]:
        """Scan files with automatic memory management."""
        processed_count = 0
        
        for file_path in directory.rglob('*'):
            if file_path.is_file():
                file_info = self.process_file(file_path)
                yield file_info
                
                processed_count += 1
                
                # Force garbage collection every 1000 files
                if processed_count % 1000 == 0:
                    gc.collect()
    
    def get_file_info_cached(self, file_path: Path) -> Dict:
        """Get file info with caching based on modification time."""
        stat_info = file_path.stat()
        cache_key = f"{file_path}:{stat_info.st_mtime}"
        
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        file_info = self.process_file(file_path)
        self.file_cache[cache_key] = file_info
        return file_info
```

### Frontend Optimization

#### Virtual Scrolling for Large Lists

```javascript
class VirtualScrollList {
    constructor(container, itemHeight, renderItem) {
        this.container = container;
        this.itemHeight = itemHeight;
        this.renderItem = renderItem;
        this.items = [];
        this.visibleItems = new Map();
        
        this.init();
    }
    
    init() {
        this.container.addEventListener('scroll', () => this.handleScroll());
        this.updateVisibleItems();
    }
    
    setItems(items) {
        this.items = items;
        this.container.style.height = `${items.length * this.itemHeight}px`;
        this.updateVisibleItems();
    }
    
    handleScroll() {
        requestAnimationFrame(() => this.updateVisibleItems());
    }
    
    updateVisibleItems() {
        const scrollTop = this.container.scrollTop;
        const containerHeight = this.container.clientHeight;
        
        const startIndex = Math.floor(scrollTop / this.itemHeight);
        const endIndex = Math.min(
            startIndex + Math.ceil(containerHeight / this.itemHeight) + 1,
            this.items.length
        );
        
        // Remove items that are no longer visible
        for (const [index, element] of this.visibleItems) {
            if (index < startIndex || index >= endIndex) {
                element.remove();
                this.visibleItems.delete(index);
            }
        }
        
        // Add new visible items
        for (let i = startIndex; i < endIndex; i++) {
            if (!this.visibleItems.has(i)) {
                const element = this.renderItem(this.items[i], i);
                element.style.position = 'absolute';
                element.style.top = `${i * this.itemHeight}px# File Organizer Bot - Developer Guide

![Developer Guide](assets/dev-banner.png)

**Complete technical documentation for developers contributing to or extending File Organizer Bot.**

---

## 🏗️ Architecture Overview

File Organizer Bot is built with a modern, modular architecture using Python backend and web frontend technologies.

### 🎯 Design Principles

- **Separation of Concerns**: Clear boundaries between modules
- **Cross-platform Compatibility**: Works on Windows, macOS, Linux
- **Modern UI/UX**: Web-based interface using modern standards
- **Extensibility**: Plugin-friendly architecture
- **Performance**: Efficient file operations and minimal resource usage
- **Safety First**: Multiple layers of data protection

### 📊 Technology Stack

#### Backend
- **Python 3.9+**: Core application logic
- **Eel**: Python-to-web bridge for UI communication
- **Watchdog**: Cross-platform file system monitoring
- **Pathlib**: Modern path handling
- **ConfigParser**: Configuration management
- **Threading**: Background processing

#### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with custom properties
- **Vanilla JavaScript**: No framework dependencies
- **Font Awesome**: Icon system
- **Web APIs**: File system access, local storage alternatives

#### Development Tools
- **Git**: Version control
- **Python Virtual Environments**: Dependency isolation
- **Black**: Code formatting
- **Pytest**: Testing framework

---

## 📁 Project Structure

```
file_organizer_bot/
├── main_eel.py                 # Main application entry point
├── config/
│   ├── settings.ini            # User configuration
│   └── rules.json             # Organization rules
├── core/
│   ├── __init__.py
│   ├── file_scanner.py        # File discovery and analysis
│   └── organizer.py           # File organization logic
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging system
│   └── config_manager.py      # Configuration handling
├── web/                       # Frontend assets
│   ├── index.html            # Main UI
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   └── app.js            # Frontend logic
│   └── assets/
│       └── icons/            # UI icons
├── logs/
│   └── organizer.log         # Application logs
├── tests/                     # Test suite
│   ├── test_scanner.py
│   ├── test_config.py
│   └── test_organizer.py
├── docs/                      # Documentation
│   ├── api.md
│   └── deployment.md
├── requirements.txt           # Python dependencies
├── README-USER.md            # User documentation
├── README-DEVELOPER.md       # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

---

## 🚀 Development Setup

### Prerequisites

- **Python 3.9+** (3.11+ recommended)
- **Git** for version control
- **Code Editor** (VS Code, PyCharm, etc.)
- **Modern Browser** (Chrome, Firefox, Safari, Edge)

### Local Development

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Development Dependencies**
   ```bash
   pip install pytest black flake8 mypy
   ```

5. **Run in Development Mode**
   ```bash
   python main_eel.py
   ```

### Development vs Production

#### Development Mode
- **Hot Reload**: Eel supports automatic reloading
- **Debug Logging**: Verbose output for troubleshooting
- **Dev Tools**: Browser developer tools accessible
- **Error Handling**: Detailed error messages

#### Production Mode
- **Optimized Assets**: Minified CSS/JS (future enhancement)
- **Error Handling**: User-friendly error messages
- **Performance**: Optimized for speed and resource usage
- **Logging**: Production-level logging

---

## 🧩 Core Components

### 1. File Scanner (`core/file_scanner.py`)

**Purpose**: Discovers, analyzes, and categorizes files for organization.

#### Key Classes

```python
class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}
        self.stats = {...}
    
    def scan_directories(self) -> Dict
    def _detect_duplicates(self)
    def create_organization_plan(self) -> Dict
    def execute_organization_plan(self, dry_run: bool = False) -> Dict
```

#### Core Methods

**`scan_directories()`**
- Recursively scans monitored directories
- Filters files based on safety rules
- Calculates file hashes for duplicate detection
- Returns comprehensive statistics

**`_detect_duplicates()`**
- Groups files by MD5 hash
- Implements intelligent "best file" selection
- Calculates space savings potential
- Marks files for duplicate handling

**`create_organization_plan()`**
- Applies file type rules and name patterns
- Resolves destination paths
- Handles edge cases and conflicts
- Returns organized plan structure

**`execute_organization_plan()`**
- Performs actual file movements
- Creates destination directories
- Handles naming conflicts
- Provides detailed operation logging

#### Extension Points

```python
# Custom file analysis
def _analyze_file_content(self, file_path: Path) -> Dict:
    """Override to add custom file analysis"""
    pass

# Custom duplicate detection
def _is_duplicate(self, file1: Dict, file2: Dict) -> bool:
    """Override for custom duplicate logic"""
    pass
```

### 2. Configuration Manager (`utils/config_manager.py`)

**Purpose**: Handles all application configuration and user settings.

#### Key Features

- **INI Format**: Human-readable configuration files
- **JSON Rules**: Flexible organization rule storage
- **Auto-creation**: Generates defaults on first run
- **Validation**: Ensures configuration integrity
- **Cross-platform**: Handles path differences

#### Configuration Sections

```ini
[GENERAL]
auto_organize = True
check_interval_minutes = 5
run_on_startup = False

[DIRECTORIES]
downloads_folder = /Users/username/Downloads
desktop_folder = /Users/username/Desktop
documents_folder = /Users/username/Documents

[ORGANIZATION]
handle_duplicates = move_to_folder
max_file_size_mb = 1000
min_file_age_hours = 1

[SAFETY]
backup_before_move = True
exclude_system_files = True
confirm_large_operations = True
```

#### Rules Schema

```json
{
  "file_type_rules": {
    "Documents": {
      "extensions": [".pdf", ".doc", ".docx"],
      "destination": "Documents/Files"
    }
  },
  "name_pattern_rules": {
    "Screenshots": {
      "patterns": ["screenshot", "screen shot"],
      "destination": "Pictures/Screenshots"
    }
  },
  "special_folders": {
    "create_unsure_folder": true,
    "unsure_folder_name": "Needs_Review"
  }
}
```

### 3. Logger (`utils/logger.py`)

**Purpose**: Comprehensive logging system for debugging and audit trails.

#### Features

- **Dual Output**: Console and file logging
- **Structured Logging**: JSON-compatible log entries
- **File Operations**: Special logging for file movements
- **Session Tracking**: Startup/shutdown logging
- **Cross-platform**: UTF-8 encoding for international filenames

#### Usage Examples

```python
from utils.logger import bot_logger

# Basic logging
bot_logger.info("Starting file scan")
bot_logger.error("Failed to access directory")
bot_logger.warning("Large file skipped")

# File operation logging
bot_logger.log_file_operation("MOVE", source_path, destination_path)

# Session logging
bot_logger.log_startup()
bot_logger.log_shutdown()
```

### 4. Web Interface (`web/`)

**Purpose**: Modern, responsive web-based user interface.

#### Architecture

- **SPA Design**: Single-page application with dynamic updates
- **Component-based**: Modular JavaScript classes
- **State Management**: Centralized application state
- **Real-time Updates**: WebSocket-like communication via Eel

#### Key JavaScript Classes

```javascript
class FileOrganizerApp {
    constructor() {
        this.currentStats = {...}
        this.init()
    }
    
    // Core operations
    async organizeFiles()
    async scanDirectories()
    
    // Settings management
    async loadSettings()
    async saveSettings()
    
    // UI updates
    updateStatus()
    updateStats()
    addLogEntry(type, message)
}
```

#### CSS Architecture

- **CSS Custom Properties**: Consistent theming system
- **Responsive Design**: Mobile-first approach
- **Component Styling**: Modular CSS organization
- **Animation System**: Smooth transitions and effects

```css
:root {
    /* Color system */
    --primary-color: #667eea;
    --bg-primary: #0f0f23;
    
    /* Typography */
    --font-family: 'Segoe UI', sans-serif;
    
    /* Spacing */
    --spacing-md: 1rem;
}
```

---

## 🔌 API Reference

### Eel-exposed Functions

File Organizer Bot uses Eel to expose Python functions to the web frontend.

#### Core Operations

```python
@eel.expose
def organize_files() -> Dict:
    """
    Organize files based on current rules and settings.
    
    Returns:
        Dict containing operation results:
        - files_moved: int
        - duplicates_handled: int
        - space_saved: int (bytes)
        - error: str (if any)
    """

@eel.expose
def scan_directories() -> Dict:
    """
    Scan monitored directories without organizing.
    
    Returns:
        Dict containing scan results:
        - stats: Dict with file counts
        - summary: Dict with breakdown by type
    """
```

#### Configuration

```python
@eel.expose
def get_settings() -> Dict:
    """Get all current configuration settings."""

@eel.expose
def save_settings(settings: Dict) -> Dict:
    """
    Save configuration settings.
    
    Args:
        settings: Dict with configuration sections
        
    Returns:
        Dict with success status and any errors
    """

@eel.expose
def get_monitored_directories() -> List[Dict]:
    """
    Get list of monitored directories with metadata.
    
    Returns:
        List of directory objects with:
        - path: str
        - exists: bool
        - file_count: int
    """
```

#### Custom Rules

```python
@eel.expose
def save_custom_rule(category: str, rule: Dict) -> Dict:
    """
    Save a custom organization rule.
    
    Args:
        category: Rule category name
        rule: Dict with extensions and destination
        
    Returns:
        Dict with success status
    """

@eel.expose
def delete_custom_rule(category: str) -> Dict:
    """Delete a custom organization rule."""
```

### Frontend API

#### JavaScript to Python Communication

```javascript
// Call Python function from JavaScript
const result = await eel.organize_files()();

// Handle results
if (result.error) {
    console.error('Organization failed:', result.error);
} else {
    console.log(`Organized ${result.files_moved} files`);
}
```

#### State Management

```javascript
class FileOrganizerApp {
    // Update application state
    updateStats() {
        this.currentStats.totalFiles = newCount;
        this.renderStats();
    }
    
    // Add log entries
    addLogEntry(type, message) {
        const timestamp = new Date().toLocaleTimeString();
        const entry = { timestamp, type, message };
        this.logEntries.unshift(entry);
        this.renderLog();
    }
}
```

---

## 🧪 Testing

### Test Structure

```
tests/
├── unit/
│   ├── test_file_scanner.py
│   ├── test_config_manager.py
│   └── test_logger.py
├── integration/
│   ├── test_organization_flow.py
│   └── test_settings_management.py
├── fixtures/
│   ├── sample_files/
│   └── test_configs/
└── conftest.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=core --cov=utils

# Run specific test file
pytest tests/unit/test_file_scanner.py

# Run with verbose output
pytest -v

# Run integration tests only
pytest tests/integration/
```

### Test Examples

#### Unit Tests

```python
# test_file_scanner.py
import pytest
from core.file_scanner import FileScanner
from pathlib import Path

class TestFileScanner:
    def setup_method(self):
        self.scanner = FileScanner()
    
    def test_scan_empty_directory(self, tmp_path):
        """Test scanning an empty directory."""
        result = self.scanner._scan_directory(tmp_path)
        assert result['files_found'] == 0
    
    def test_duplicate_detection(self, sample_files):
        """Test duplicate file detection."""
        # Create test files with same content
        file1 = sample_files / "test1.txt"
        file2 = sample_files / "test2.txt"
        content = "identical content"
        
        file1.write_text(content)
        file2.write_text(content)
        
        self.scanner.scanned_files = [
            self.scanner._get_file_info(file1),
            self.scanner._get_file_info(file2)
        ]
        
        self.scanner._detect_duplicates()
        assert len(self.scanner.duplicates) == 1
```

#### Integration Tests

```python
# test_organization_flow.py
import pytest
from pathlib import Path
from main_eel import bot

class TestOrganizationFlow:
    def test_full_organization_cycle(self, tmp_path):
        """Test complete organization workflow."""
        # Setup test environment
        test_dir = tmp_path / "test_files"
        test_dir.mkdir()
        
        # Create test files
        (test_dir / "document.pdf").write_text("PDF content")
        (test_dir / "image.jpg").write_bytes(b"JPG content")
        
        # Configure scanner to use test directory
        # ... configuration setup ...
        
        # Run organization
        result = bot.organize_now()
        
        # Verify results
        assert result['files_moved'] == 2
        assert not (test_dir / "document.pdf").exists()
        assert (tmp_path / "Documents" / "Files" / "document.pdf").exists()
```

### Test Fixtures

```python
# conftest.py
import pytest
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def sample_files():
    """Create temporary directory with sample files."""
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create various file types
    (temp_dir / "document.pdf").write_text("PDF content")
    (temp_dir / "image.jpg").write_bytes(b"JPG data")
    (temp_dir / "archive.zip").write_bytes(b"ZIP data")
    
    yield temp_dir
    
    # Cleanup
    shutil.rmtree(temp_dir)

@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'GENERAL': {
            'auto_organize': 'True',
            'check_interval_minutes': '5'
        },
        'ORGANIZATION': {
            'max_file_size_mb': '1000'
        }
    }
```

---

## 🎨 Frontend Development

### Component Architecture

The frontend follows a component-based architecture using vanilla JavaScript.

#### Core Components

```javascript
// Main application class
class FileOrganizerApp {
    // Component lifecycle
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    // Event handling
    bindEvents() {
        document.getElementById('organize-btn')
            .addEventListener('click', () => this.organizeFiles());
    }
}

// Modal management
class ModalManager {
    show(modalId) {
        document.getElementById(modalId).classList.add('show');
    }
    
    hide(modalId) {
        document.getElementById(modalId).classList.remove('show');
    }
}

// Settings management
class SettingsManager {
    async load() {
        const settings =
        element.style.top = `${i * this.itemHeight}px`;
                element.style.height = `${this.itemHeight}px`;
                
                this.container.appendChild(element);
                this.visibleItems.set(i, element);
            }
        }
    }
}

// Usage for file list
const fileList = new VirtualScrollList(
    document.getElementById('file-list'),
    50, // Item height in pixels
    (file, index) => {
        const div = document.createElement('div');
        div.className = 'file-item';
        div.innerHTML = `
            <span class="file-name">${file.name}</span>
            <span class="file-size">${formatFileSize(file.size)}</span>
        `;
        return div;
    }
);
```

#### Debounced Operations

```javascript
// Utility functions for performance
const debounce = (func, wait) => {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
};

const throttle = (func, limit) => {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
};

// Application usage
class PerformantFileOrganizerApp {
    constructor() {
        // Debounced status updates to prevent excessive API calls
        this.updateStatus = debounce(this.updateStatusImmediate.bind(this), 1000);
        
        // Throttled scroll handling for large lists
        this.handleScroll = throttle(this.handleScrollImmediate.bind(this), 100);
        
        this.init();
    }
    
    updateStatusImmediate() {
        // Actual status update logic
        eel.get_status()().then(status => {
            this.renderStatus(status);
        });
    }
    
    handleScrollImmediate() {
        // Actual scroll handling logic
        this.updateVisibleItems();
    }
}
```

#### Batch DOM Updates

```javascript
class DOMBatcher {
    constructor() {
        this.updates = [];
        this.scheduled = false;
    }
    
    schedule(updateFunction) {
        this.updates.push(updateFunction);
        
        if (!this.scheduled) {
            this.scheduled = true;
            requestAnimationFrame(() => {
                this.flush();
            });
        }
    }
    
    flush() {
        // Execute all DOM updates in a single frame
        this.updates.forEach(update => update());
        this.updates = [];
        this.scheduled = false;
    }
}

// Usage
const domBatcher = new DOMBatcher();

// Instead of immediate DOM updates
function addLogEntries(entries) {
    entries.forEach(entry => {
        domBatcher.schedule(() => {
            const element = createLogElement(entry);
            document.getElementById('activity-log').appendChild(element);
        });
    });
}
```

---

## 📊 Monitoring & Analytics

### Application Metrics

#### Custom Metrics Dashboard

```python
# metrics_server.py
from flask import Flask, jsonify
import psutil
import time
from datetime import datetime, timedelta

app = Flask(__name__)

class MetricsCollector:
    def __init__(self):
        self.metrics = {
            'files_processed': 0,
            'files_organized': 0,
            'duplicates_found': 0,
            'space_saved': 0,
            'errors': 0,
            'uptime': time.time()
        }
        self.performance_data = []
    
    def record_operation(self, operation_type, duration, success=True):
        """Record an operation for performance tracking."""
        self.performance_data.append({
            'timestamp': datetime.now(),
            'operation': operation_type,
            'duration': duration,
            'success': success
        })
        
        # Keep only last 1000 operations
        if len(self.performance_data) > 1000:
            self.performance_data = self.performance_data[-1000:]
    
    def get_system_metrics(self):
        """Get current system metrics."""
        return {
            'cpu_percent': psutil.cpu_percent(),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent,
            'active_threads': len(psutil.Process().threads())
        }
    
    def get_performance_summary(self, hours=24):
        """Get performance summary for last N hours."""
        cutoff = datetime.now() - timedelta(hours=hours)
        recent_ops = [op for op in self.performance_data if op['timestamp'] > cutoff]
        
        if not recent_ops:
            return {}
        
        total_ops = len(recent_ops)
        successful_ops = sum(1 for op in recent_ops if op['success'])
        avg_duration = sum(op['duration'] for op in recent_ops) / total_ops
        
        return {
            'total_operations': total_ops,
            'success_rate': successful_ops / total_ops * 100,
            'average_duration': avg_duration,
            'operations_per_hour': total_ops / hours
        }

metrics_collector = MetricsCollector()

@app.route('/metrics')
def get_metrics():
    """Prometheus-compatible metrics endpoint."""
    system_metrics = metrics_collector.get_system_metrics()
    performance = metrics_collector.get_performance_summary()
    
    return jsonify({
        'application': metrics_collector.metrics,
        'system': system_metrics,
        'performance': performance,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/health')
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'uptime': time.time() - metrics_collector.metrics['uptime'],
        'timestamp': datetime.now().isoformat()
    })
```

#### Performance Monitoring

```python
# performance_monitor.py
import functools
import time
import threading
from collections import defaultdict
from typing import Dict, List

class PerformanceMonitor:
    def __init__(self):
        self.operation_times = defaultdict(list)
        self.operation_counts = defaultdict(int)
        self.lock = threading.Lock()
    
    def monitor(self, operation_name: str):
        """Decorator for monitoring function performance."""
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                start_time = time.time()
                try:
                    result = func(*args, **kwargs)
                    success = True
                except Exception as e:
                    success = False
                    raise
                finally:
                    duration = time.time() - start_time
                    self.record_operation(operation_name, duration, success)
                return result
            return wrapper
        return decorator
    
    def record_operation(self, operation: str, duration: float, success: bool):
        """Record operation performance data."""
        with self.lock:
            self.operation_times[operation].append(duration)
            self.operation_counts[operation] += 1
            
            # Keep only last 100 measurements per operation
            if len(self.operation_times[operation]) > 100:
                self.operation_times[operation] = self.operation_times[operation][-100:]
    
    def get_stats(self) -> Dict:
        """Get performance statistics."""
        with self.lock:
            stats = {}
            for operation, times in self.operation_times.items():
                if times:
                    stats[operation] = {
                        'count': len(times),
                        'avg_duration': sum(times) / len(times),
                        'min_duration': min(times),
                        'max_duration': max(times),
                        'total_calls': self.operation_counts[operation]
                    }
            return stats

# Global monitor instance
performance_monitor = PerformanceMonitor()

# Usage example
@performance_monitor.monitor('file_scan')
def scan_directory(directory):
    """Monitored function for directory scanning."""
    # ... scanning logic ...
    pass

@performance_monitor.monitor('file_organization')
def organize_files(files):
    """Monitored function for file organization."""
    # ... organization logic ...
    pass
```

### Error Tracking

#### Error Collection and Reporting

```python
# error_tracker.py
import traceback
import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional
import hashlib

class ErrorTracker:
    def __init__(self):
        self.errors = []
        self.error_counts = {}
    
    def capture_exception(self, exception: Exception, context: Dict = None):
        """Capture and track an exception."""
        error_id = str(uuid.uuid4())
        
        # Create error fingerprint for grouping similar errors
        error_type = type(exception).__name__
        error_message = str(exception)
        stack_trace = traceback.format_exc()
        
        fingerprint = hashlib.md5(
            f"{error_type}:{error_message}".encode()
        ).hexdigest()
        
        error_data = {
            'id': error_id,
            'fingerprint': fingerprint,
            'type': error_type,
            'message': error_message,
            'stack_trace': stack_trace,
            'timestamp': datetime.now().isoformat(),
            'context': context or {}
        }
        
        self.errors.append(error_data)
        
        # Update error counts
        if fingerprint in self.error_counts:
            self.error_counts[fingerprint] += 1
        else:
            self.error_counts[fingerprint] = 1
        
        # Keep only last 1000 errors
        if len(self.errors) > 1000:
            self.errors = self.errors[-1000:]
        
        return error_id
    
    def get_error_summary(self) -> Dict:
        """Get summary of all errors."""
        if not self.errors:
            return {'total_errors': 0, 'error_groups': []}
        
        # Group errors by fingerprint
        error_groups = {}
        for error in self.errors:
            fingerprint = error['fingerprint']
            if fingerprint not in error_groups:
                error_groups[fingerprint] = {
                    'count': 0,
                    'first_seen': error['timestamp'],
                    'last_seen': error['timestamp'],
                    'type': error['type'],
                    'message': error['message'],
                    'sample_stack_trace': error['stack_trace']
                }
            
            error_groups[fingerprint]['count'] += 1
            error_groups[fingerprint]['last_seen'] = error['timestamp']
        
        return {
            'total_errors': len(self.errors),
            'unique_errors': len(error_groups),
            'error_groups': list(error_groups.values())
        }

# Global error tracker
error_tracker = ErrorTracker()

def capture_exception(exception: Exception, context: Dict = None):
    """Global function to capture exceptions."""
    return error_tracker.capture_exception(exception, context)

# Context manager for automatic error capture
class ErrorCapture:
    def __init__(self, context: Dict = None):
        self.context = context or {}
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            capture_exception(exc_value, self.context)
        return False  # Don't suppress the exception

# Usage examples
def risky_operation(file_path):
    with ErrorCapture({'operation': 'file_processing', 'file': str(file_path)}):
        # ... risky code ...
        pass
```

---

## 🔒 Security Considerations

### File System Security

#### Safe File Operations

```python
# security.py
import os
import stat
from pathlib import Path
from typing import List, Set

class SecurityManager:
    def __init__(self):
        # Define system directories that should never be touched
        self.protected_paths = {
            # Windows system paths
            Path("C:\\Windows"),
            Path("C:\\Program Files"),
            Path("C:\\Program Files (x86)"),
            Path("C:\\ProgramData"),
            
            # Unix system paths
            Path("/bin"),
            Path("/sbin"),
            Path("/usr"),
            Path("/etc"),
            Path("/var"),
            Path("/sys"),
            Path("/proc"),
            
            # macOS system paths
            Path("/System"),
            Path("/Library"),
            Path("/Applications")
        }
        
        # Dangerous file extensions that should never be moved
        self.dangerous_extensions = {
            '.exe', '.bat', '.cmd', '.com', '.scr', '.pif',
            '.dll', '.sys', '.drv', '.ocx', '.cpl', '.msi',
            '.sh', '.bash', '.zsh', '.fish', '.ps1'
        }
    
    def is_safe_to_organize(self, file_path: Path) -> bool:
        """Check if a file is safe to organize."""
        try:
            # Check if file is in protected directory
            if self.is_in_protected_directory(file_path):
                return False
            
            # Check if file has dangerous extension
            if file_path.suffix.lower() in self.dangerous_extensions:
                return False
            
            # Check if file is currently in use
            if self.is_file_in_use(file_path):
                return False
            
            # Check file permissions
            if not self.has_safe_permissions(file_path):
                return False
            
            return True
            
        except Exception as e:
            # If we can't determine safety, err on the side of caution
            bot_logger.warning(f"Could not verify safety of {file_path}: {e}")
            return False
    
    def is_in_protected_directory(self, file_path: Path) -> bool:
        """Check if file is in a protected system directory."""
        try:
            resolved_path = file_path.resolve()
            for protected_path in self.protected_paths:
                try:
                    resolved_protected = protected_path.resolve()
                    if resolved_path.is_relative_to(resolved_protected):
                        return True
                except (OSError, ValueError):
                    # Path resolution failed, skip this check
                    continue
            return False
        except Exception:
            # If resolution fails, consider it protected
            return True
    
    def is_file_in_use(self, file_path: Path) -> bool:
        """Check if file is currently in use (platform-specific)."""
        try:
            # Try to open file exclusively to see if it's in use
            with open(file_path, 'r+b') as f:
                pass
            return False
        except (OSError, IOError, PermissionError):
            # File is likely in use or we don't have permission
            return True
    
    def has_safe_permissions(self, file_path: Path) -> bool:
        """Check if file has safe permissions for organization."""
        try:
            file_stat = file_path.stat()
            
            # Check if file is readable and writable by user
            if not (os.access(file_path, os.R_OK) and os.access(file_path, os.W_OK)):
                return False
            
            # On Unix systems, check for setuid/setgid bits
            if hasattr(stat, 'S_ISUID') and hasattr(stat, 'S_ISGID'):
                if file_stat.st_mode & (stat.S_ISUID | stat.S_ISGID):
                    return False
            
            return True
            
        except Exception:
            return False
    
    def sanitize_destination_path(self, destination: Path) -> Path:
        """Sanitize destination path to prevent directory traversal."""
        try:
            # Resolve to absolute path and normalize
            resolved = destination.resolve()
            
            # Ensure path doesn't contain '..' components
            parts = resolved.parts
            if '..' in parts or '.' in parts:
                raise ValueError("Invalid path contains relative components")
            
            # Ensure path is not in protected directories
            if self.is_in_protected_directory(resolved):
                raise ValueError("Destination is in protected directory")
            
            return resolved
            
        except Exception as e:
            raise ValueError(f"Invalid destination path: {e}")

# Global security manager
security_manager = SecurityManager()

def secure_file_move(source: Path, destination: Path) -> bool:
    """Safely move a file with security checks."""
    try:
        # Validate source file
        if not security_manager.is_safe_to_organize(source):
            bot_logger.warning(f"Refused to move unsafe file: {source}")
            return False
        
        # Sanitize destination
        safe_destination = security_manager.sanitize_destination_path(destination)
        
        # Ensure destination directory exists
        safe_destination.parent.mkdir(parents=True, exist_ok=True)
        
        # Perform the move
        source.rename(safe_destination)
        
        bot_logger.info(f"Safely moved: {source} -> {safe_destination}")
        return True
        
    except Exception as e:
        bot_logger.error(f"Failed to safely move {source}: {e}")
        return False
```

### Input Validation

#### Configuration Validation

```python
# validation.py
import re
from pathlib import Path
from typing import Any, Dict, List, Union
import json

class ConfigValidator:
    def __init__(self):
        self.max_path_length = 260  # Windows MAX_PATH limitation
        self.valid_extensions = re.compile(r'^\.[a-zA-Z0-9]+// Settings management
class SettingsManager {
    async load() {
        const settings = await eel.get_settings()();
        this.populateForm(settings);
    }
    
    async save(formData) {
        const result = await eel.save_settings(formData)();
        return result.success;
    }
}
```

#### State Management Pattern

```javascript
// Centralized state management
const AppState = {
    data: {
        stats: { filesOrganized: 0, spaceSaved: 0 },
        status: { running: false, autoOrganize: false },
        directories: []
    },
    
    update(path, value) {
        // Update nested state
        this.setNestedProperty(this.data, path, value);
        this.notify(path, value);
    },
    
    subscribe(path, callback) {
        // Subscribe to state changes
        if (!this.subscribers[path]) {
            this.subscribers[path] = [];
        }
        this.subscribers[path].push(callback);
    }
};
```

### CSS Architecture

#### Design System

```css
/* Design tokens */
:root {
    /* Colors - Primary Palette */
    --primary-color: #667eea;
    --primary-dark: #5a67d8;
    --secondary-color: #764ba2;
    --accent-color: #f093fb;
    
    /* Colors - Semantic */
    --success-color: #48bb78;
    --warning-color: #ed8936;
    --error-color: #f56565;
    --info-color: #4299e1;
    
    /* Typography Scale */
    --font-size-xs: 0.75rem;    /* 12px */
    --font-size-sm: 0.875rem;   /* 14px */
    --font-size-base: 1rem;     /* 16px */
    --font-size-lg: 1.125rem;   /* 18px */
    --font-size-xl: 1.25rem;    /* 20px */
    --font-size-2xl: 1.5rem;    /* 24px */
    
    /* Spacing Scale */
    --spacing-xs: 0.25rem;   /* 4px */
    --spacing-sm: 0.5rem;    /* 8px */
    --spacing-md: 1rem;      /* 16px */
    --spacing-lg: 1.5rem;    /* 24px */
    --spacing-xl: 2rem;      /* 32px */
    --spacing-2xl: 3rem;     /* 48px */
    
    /* Border Radius */
    --radius-sm: 0.375rem;   /* 6px */
    --radius-md: 0.5rem;     /* 8px */
    --radius-lg: 0.75rem;    /* 12px */
    --radius-xl: 1rem;       /* 16px */
}
```

#### Component Styling

```css
/* Card component */
.card {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow-lg);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    box-shadow: var(--shadow-xl);
    transform: translateY(-2px);
}

/* Button system */
.btn {
    display: inline-flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: var(--spacing-md) var(--spacing-lg);
    border: none;
    border-radius: var(--radius-md);
    font-size: var(--font-size-base);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    box-shadow: var(--shadow-md);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}
```

#### Animation System

```css
/* Loading animations */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

@keyframes shimmer {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

@keyframes ripple-animation {
    to {
        transform: scale(4);
        opacity: 0;
    }
}

/* Progress bar animations */
.progress-fill {
    position: relative;
    transition: width 0.5s ease;
}

.progress-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    animation: shimmer 2s infinite;
}
```

---

## 🔧 Configuration & Deployment

### Environment Configuration

#### Development Environment

```python
# dev_config.py
import os

class DevelopmentConfig:
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    EEL_PORT = 8000
    EEL_HOST = 'localhost'
    AUTO_RELOAD = True
    
    # File scanning settings
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB in dev
    SCAN_INTERVAL = 30  # 30 seconds in dev
    
    # Safety settings
    DRY_RUN_MODE = True
    CONFIRM_OPERATIONS = True
```

#### Production Environment

```python
# prod_config.py
class ProductionConfig:
    DEBUG = False
    LOG_LEVEL = 'INFO'
    EEL_PORT = 0  # Random available port
    EEL_HOST = '127.0.0.1'
    AUTO_RELOAD = False
    
    # File scanning settings
    MAX_FILE_SIZE = 1000 * 1024 * 1024  # 1GB in production
    SCAN_INTERVAL = 300  # 5 minutes in production
    
    # Safety settings
    DRY_RUN_MODE = False
    CONFIRM_OPERATIONS = True
```

### Build & Distribution

#### Creating Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed --name "FileOrganizerBot" main_eel.py

# Include web assets
pyinstaller --onefile --windowed --add-data "web;web" main_eel.py

# Advanced options
pyinstaller --onefile \
    --windowed \
    --name "FileOrganizerBot" \
    --icon "assets/icon.ico" \
    --add-data "web;web" \
    --add-data "config;config" \
    --hidden-import "watchdog.observers" \
    main_eel.py
```

#### Distribution Package Structure

```
FileOrganizerBot-v1.0.0/
├── FileOrganizerBot.exe       # Main executable
├── web/                       # Web assets
├── config/                    # Default configurations
├── docs/                      # Documentation
├── README.md                  # User guide
├── LICENSE                    # License file
└── installer/                 # Installation scripts
    ├── install.bat           # Windows installer
    ├── install.sh            # Unix installer
    └── uninstall.bat         # Windows uninstaller
```

### Docker Deployment

#### Dockerfile

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 organizer
USER organizer

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000 || exit 1

# Start application
CMD ["python", "main_eel.py"]
```

#### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  file-organizer:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
      - ./config:/app/config
      - ./logs:/app/logs
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
    restart: unless-stopped
    
  # Optional: Add monitoring
  monitoring:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
```

---

## 🔄 Contributing Guidelines

### Development Workflow

#### Git Workflow

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/file-organizer-bot.git
cd file-organizer-bot

# 2. Create feature branch
git checkout -b feature/new-feature-name

# 3. Make changes and commit
git add .
git commit -m "feat: add new feature description"

# 4. Push and create PR
git push origin feature/new-feature-name
```

#### Commit Message Convention

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance tasks

**Examples:**
```
feat(scanner): add duplicate detection algorithm
fix(ui): resolve modal close button issue
docs(readme): update installation instructions
style(css): improve button hover animations
refactor(config): simplify settings management
test(scanner): add unit tests for file filtering
chore(deps): update dependencies to latest versions
```

### Code Standards

#### Python Style Guide

```python
# Follow PEP 8 with these specifics:

# Imports
from pathlib import Path
from typing import Dict, List, Optional
import logging

# Class definitions
class FileScanner:
    """File scanning and analysis system.
    
    This class handles discovery, analysis, and categorization
    of files for organization purposes.
    """
    
    def __init__(self) -> None:
        self.scanned_files: List[Dict] = []
        self.logger = logging.getLogger(__name__)
    
    def scan_directories(self, directories: List[Path]) -> Dict:
        """Scan directories for files to organize.
        
        Args:
            directories: List of directory paths to scan
            
        Returns:
            Dictionary containing scan statistics and results
            
        Raises:
            PermissionError: If directory access is denied
            FileNotFoundError: If directory doesn't exist
        """
        pass

# Constants
MAX_FILE_SIZE_MB = 1000
DEFAULT_SCAN_INTERVAL = 300
SUPPORTED_EXTENSIONS = {'.pdf', '.doc', '.docx'}

# Type hints
def process_file(file_path: Path) -> Optional[Dict]:
    """Process a single file and return metadata."""
    pass
```

#### JavaScript Style Guide

```javascript
// Use modern ES6+ features

// Class definitions
class FileOrganizerApp {
    constructor() {
        this.state = {
            isScanning: false,
            totalFiles: 0,
            organizedFiles: 0
        };
        
        this.init();
    }
    
    /**
     * Initialize the application
     * Sets up event listeners and loads initial data
     */
    async init() {
        try {
            await this.loadConfiguration();
            this.bindEvents();
            this.startStatusPolling();
        } catch (error) {
            console.error('Failed to initialize app:', error);
        }
    }
    
    /**
     * Organize files based on current rules
     * @returns {Promise<Object>} Organization results
     */
    async organizeFiles() {
        if (this.state.isScanning) {
            throw new Error('Cannot organize while scanning');
        }
        
        this.state.isScanning = true;
        
        try {
            const result = await eel.organize_files()();
            this.updateStats(result);
            return result;
        } finally {
            this.state.isScanning = false;
        }
    }
}

// Constants
const CONFIG = {
    POLL_INTERVAL: 5000,
    MAX_LOG_ENTRIES: 100,
    ANIMATION_DURATION: 300
};

// Utility functions
const formatFileSize = (bytes) => {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;
    
    while (size >= 1024 && unitIndex < units.length - 1) {
        size /= 1024;
        unitIndex++;
    }
    
    return `${size.toFixed(1)} ${units[unitIndex]}`;
};
```

#### CSS Naming Convention

```css
/* BEM methodology */

/* Block */
.card { }

/* Element */
.card__header { }
.card__content { }
.card__footer { }

/* Modifier */
.card--large { }
.card--highlighted { }
.card__header--centered { }

/* State */
.card.is-loading { }
.card.is-active { }
.card.is-disabled { }

/* Utility classes */
.u-margin-bottom-lg { }
.u-text-center { }
.u-hidden { }
```

### Testing Requirements

#### Test Coverage

- **Minimum 80% code coverage** for new features
- **Unit tests** for all core functionality
- **Integration tests** for critical workflows
- **E2E tests** for user-facing features

#### Test Categories

```python
# Unit tests - Fast, isolated
def test_file_hash_calculation():
    """Test MD5 hash calculation accuracy."""
    pass

# Integration tests - Multiple components
def test_scan_and_organize_workflow():
    """Test complete scan-to-organize workflow."""
    pass

# Performance tests - Speed and memory
def test_large_directory_scan_performance():
    """Test scanning performance with 10k+ files."""
    pass

# Security tests - Safety and permissions
def test_system_file_exclusion():
    """Test that system files are never touched."""
    pass
```

### Documentation Requirements

#### Code Documentation

```python
def organize_files(directories: List[Path], 
                  rules: Dict, 
                  dry_run: bool = False) -> Dict:
    """Organize files according to specified rules.
    
    This function scans the provided directories and organizes files
    based on the given rules. It can run in dry-run mode for testing.
    
    Args:
        directories: List of directory paths to scan
        rules: Dictionary containing organization rules
        dry_run: If True, only simulate organization without moving files
        
    Returns:
        Dictionary containing:
            - files_moved: Number of files organized
            - files_skipped: Number of files skipped
            - errors: List of any errors encountered
            - space_saved: Bytes of space saved from duplicate handling
            
    Raises:
        ValueError: If directories list is empty
        PermissionError: If insufficient permissions for file operations
        
    Example:
        >>> rules = {"Documents": {"extensions": [".pdf"]}}
        >>> result = organize_files([Path("/Downloads")], rules, dry_run=True)
        >>> print(f"Would move {result['files_moved']} files")
    """
    pass
```

#### API Documentation

Use OpenAPI/Swagger format for API endpoints:

```yaml
# api-docs.yaml
openapi: 3.0.0
info:
  title: File Organizer Bot API
  version: 1.0.0
  description: Internal API for file organization operations

paths:
  /api/organize:
    post:
      summary: Organize files
      description: Organize files based on current rules and settings
      responses:
        '200':
          description: Organization completed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  files_moved:
                    type: integer
                    description: Number of files organized
                  space_saved:
                    type: integer
                    description: Bytes of space saved
```

---

## 🐛 Debugging & Troubleshooting

### Development Debugging

#### Python Debugging

```python
# Debug logging
import logging

# Enable debug mode
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Debug specific components
logger.debug(f"Scanning directory: {directory}")
logger.debug(f"Found {len(files)} files")
logger.debug(f"Organization plan: {plan}")

# Performance debugging
import time
import cProfile

def profile_function():
    start_time = time.time()
    # ... function code ...
    end_time = time.time()
    logger.info(f"Function took {end_time - start_time:.2f} seconds")

# Memory debugging
import tracemalloc

tracemalloc.start()
# ... code to profile ...
current, peak = tracemalloc.get_traced_memory()
print(f"Current memory usage: {current / 1024 / 1024:.1f} MB")
print(f"Peak memory usage: {peak / 1024 / 1024:.1f} MB")
tracemalloc.stop()
```

#### Frontend Debugging

```javascript
// Enable verbose logging
const DEBUG = true;

const logger = {
    debug: (...args) => DEBUG && console.log('[DEBUG]', ...args),
    info: (...args) => console.log('[INFO]', ...args),
    warn: (...args) => console.warn('[WARN]', ...args),
    error: (...args) => console.error('[ERROR]', ...args)
};

// Debug Eel communication
eel.set_host('ws://localhost:8000');

// Monitor all Eel calls
const originalEel = window.eel;
window.eel = new Proxy(originalEel, {
    get(target, prop) {
        if (typeof target[prop] === 'function') {
            return (...args) => {
                logger.debug(`Calling eel.${prop}`, args);
                const result = target[prop](...args);
                if (result instanceof Promise) {
                    return result.then(res => {
                        logger.debug(`eel.${prop} result:`, res);
                        return res;
                    });
                }
                return result;
            };
        }
        return target[prop];
    }
});
```

### Common Issues & Solutions

#### Performance Issues

**Issue**: Slow file scanning
```python
# Solution: Implement caching and batch processing
class OptimizedFileScanner:
    def __init__(self):
        self.file_cache = {}
        self.batch_size = 100
    
    def scan_with_cache(self, directory):
        cache_key = f"{directory}:{directory.stat().st_mtime}"
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        # Batch process files
        files = list(directory.iterdir())
        for i in range(0, len(files), self.batch_size):
            batch = files[i:i + self.batch_size]
            self.process_batch(batch)
```

**Issue**: Memory usage with large directories
```python
# Solution: Use generators and streaming
def scan_large_directory(directory):
    """Scan directory using generator to reduce memory usage."""
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            yield process_file(file_path)
            # Process one file at a time instead of loading all into memory
```

#### UI Responsiveness

**Issue**: UI freezing during operations
```javascript
// Solution: Use Web Workers for heavy operations
class WorkerManager {
    async organizeFiles() {
        return new Promise((resolve, reject) => {
            const worker = new Worker('js/organizer-worker.js');
            
            worker.postMessage({ command: 'organize' });
            
            worker.onmessage = (event) => {
                const { type, data } = event.data;
                
                if (type === 'progress') {
                    this.updateProgress(data.progress);
                } else if (type === 'complete') {
                    worker.terminate();
                    resolve(data);
                } else if (type === 'error') {
                    worker.terminate();
                    reject(new Error(data.message));
                }
            };
        });
    }
}
```

#### Cross-platform Issues

**Issue**: Path handling differences
```python
# Solution: Always use pathlib
from pathlib import Path
import os

def normalize_path(path_str):
    """Normalize path for cross-platform compatibility."""
    path = Path(path_str)
    
    # Handle Windows drive letters
    if os.name == 'nt' and len(str(path)) > 1 and str(path)[1] == ':':
        return path.resolve()
    
    # Handle Unix-style paths
    return path.expanduser().resolve()
```

### Monitoring & Metrics

#### Application Metrics

```python
# metrics.py
import time
from collections import defaultdict, deque
from typing import Dict, List

class MetricsCollector:
    def __init__(self):
        self.counters = defaultdict(int)
        self.timers = defaultdict(list)
        self.gauges = {}
    
    def increment(self, metric: str, value: int = 1):
        """Increment a counter metric."""
        self.counters[metric] += value
    
    def time_operation(self, metric: str):
        """Context manager for timing operations."""
        return TimerContext(self, metric)
    
    def set_gauge(self, metric: str, value: float):
        """Set a gauge metric value."""
        self.gauges[metric] = value
    
    def get_metrics(self) -> Dict:
        """Get all current metrics."""
        return {
            'counters': dict(self.counters),
            'timers': {k: {
                'count': len(v),
                'avg': sum(v) / len(v) if v else 0,
                'min': min(v) if v else 0,
                'max': max(v) if v else 0
            } for k, v in self.timers.items()},
            'gauges': self.gauges.copy()
        }

class TimerContext:
    def __init__(self, collector: MetricsCollector, metric: str):
        self.collector = collector
        self.metric = metric
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start_time
        self.collector.timers[self.metric].append(duration)

# Usage
metrics = MetricsCollector()

def scan_directories():
    with metrics.time_operation('scan_duration'):
        # ... scanning logic ...
        metrics.increment('files_scanned', files_found)
        metrics.set_gauge('scan_progress', progress_percentage)
```

#### Health Checks

```python
# health.py
from typing import Dict, List
import psutil
import time

class HealthChecker:
    def __init__(self):
        self.checks = []
        self.last_check = 0
        self.check_interval = 30  # seconds
    
    def add_check(self, name: str, check_func):
        """Add a health check function."""
        self.checks.append((name, check_func))
    
    def run_checks(self) -> Dict:
        """Run all health checks."""
        now = time.time()
        if now - self.last_check < self.check_interval:
            return self.cached_results
        
        results = {}
        overall_healthy = True
        
        for name, check_func in self.checks:
            try:
                result = check_func()
                results[name] = {
                    'status': 'healthy' if result else 'unhealthy',
                    'timestamp': now
                }
                if not result:
                    overall_healthy = False
            except Exception as e:
                results[name] = {
                    'status': 'error',
                    'error': str(e),
                    'timestamp': now
                }
                overall_healthy = False
        
        results['overall'] = {
            'status': 'healthy' if overall_healthy else 'unhealthy',
            'timestamp': now
        }
        
        self.cached_results = results
        self.last_check = now
        return results

# Health check functions
def check_disk_space():
    """Check if sufficient disk space is available."""
    usage = psutil.disk_usage('/')
    free_percent = (usage.free / usage.total) * 100
    return free_percent > 10  # At least 10% free space

def check_memory_usage():
    """Check if memory usage is reasonable."""
    memory = psutil.virtual_memory()
    return memory.percent < 90  # Less than 90% memory usage

def check_file_permissions():
    """Check if we can access monitored directories."""
    from utils.config_manager import config_manager
    directories = config_manager.get_directories_to_monitor()
    
    for directory in directories:
        if not directory.exists():
            return False
        if not os.access(directory, os.R_OK | os.W_OK):
            return False
    
    return True

# Setup health checker
health_checker = HealthChecker()
health_checker.add_check('disk_space', check_disk_space)
health_checker.add_check('memory_usage', check_memory_usage)
health_checker.add_check('file_permissions', check_file_permissions)
```

---

## 🚀 Performance Optimization

### Backend Optimization

#### File I/O Optimization

```python
import asyncio
import aiofiles
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

class AsyncFileScanner:
    def __init__(self, max_workers=4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def scan_directory_async(self, directory: Path):
        """Asynchronously scan directory for better performance."""
        loop = asyncio.get_event_loop()
        
        # Get file list in thread pool to avoid blocking
        files = await loop.run_in_executor(
            self.executor, 
            lambda: list(directory.rglob('*'))
        )
        
        # Process files concurrently
        tasks = []
        for file_path in files:
            if file_path.is_file():
                task = self.process_file_async(file_path)
                tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in results if not isinstance(r, Exception)]
    
    async def process_file_async(self, file_path: Path):
        """Process file asynchronously."""
        loop = asyncio.get_event_loop()
        
        # Get file stats in thread pool
        stats = await loop.run_in_executor(
            self.executor,
            lambda: file_path.stat()
        )
        
        # Calculate hash for small files only
        if stats.st_size < 10 * 1024 * 1024:  # 10MB
            file_hash = await self.calculate_hash_async(file_path)
        else:
            file_hash = None
        
        return {
            'path': file_path,
            'size': stats.st_size,
            'modified': stats.st_mtime,
            'hash': file_hash
        }
    
    async def calculate_hash_async(self, file_path: Path):
        """Calculate file hash asynchronously."""
        import hashlib
        
        hash_md5 = hashlib.md5()
        
        async with aiofiles.open(file_path, 'rb') as f:
            while chunk := await f.read(8192):
                hash_md5.update(chunk)
        
        return hash_md5.hexdigest()
```

#### Memory Management

```python
import gc
import weakref
from typing import Iterator

class MemoryEfficientScanner:
    def __init__(self):
        self.file_cache = weakref.WeakValueDictionary()
    
    def scan_with_memory_management(self, directory: Path) -> Iterator[Dict]:
        """Scan files with automatic memory management."""
        processed_count = 0
        
        for file_path in directory.rglob('*'):
            if file_path.is_file():
                file_info = self.process_file(file_path)
                yield file_info
                
                processed_count += 1
                
                # Force garbage collection every 1000 files
                if processed_count % 1000 == 0:
                    gc.collect()
    
    def get_file_info_cached(self, file_path: Path) -> Dict:
        """Get file info with caching based on modification time."""
        stat_info = file_path.stat()
        cache_key = f"{file_path}:{stat_info.st_mtime}"
        
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        file_info = self.process_file(file_path)
        self.file_cache[cache_key] = file_info
        return file_info
```

### Frontend Optimization

#### Virtual Scrolling for Large Lists

```javascript
class VirtualScrollList {
    constructor(container, itemHeight, renderItem) {
        this.container = container;
        this.itemHeight = itemHeight;
        this.renderItem = renderItem;
        this.items = [];
        this.visibleItems = new Map();
        
        this.init();
    }
    
    init() {
        this.container.addEventListener('scroll', () => this.handleScroll());
        this.updateVisibleItems();
    }
    
    setItems(items) {
        this.items = items;
        this.container.style.height = `${items.length * this.itemHeight}px`;
        this.updateVisibleItems();
    }
    
    handleScroll() {
        requestAnimationFrame(() => this.updateVisibleItems());
    }
    
    updateVisibleItems() {
        const scrollTop = this.container.scrollTop;
        const containerHeight = this.container.clientHeight;
        
        const startIndex = Math.floor(scrollTop / this.itemHeight);
        const endIndex = Math.min(
            startIndex + Math.ceil(containerHeight / this.itemHeight) + 1,
            this.items.length
        );
        
        // Remove items that are no longer visible
        for (const [index, element] of this.visibleItems) {
            if (index < startIndex || index >= endIndex) {
                element.remove();
                this.visibleItems.delete(index);
            }
        }
        
        // Add new visible items
        for (let i = startIndex; i < endIndex; i++) {
            if (!this.visibleItems.has(i)) {
                const element = this.renderItem(this.items[i], i);
                element.style.position = 'absolute';
                element.style.top = `${i * this.itemHeight}px# File Organizer Bot - Developer Guide

![Developer Guide](assets/dev-banner.png)

**Complete technical documentation for developers contributing to or extending File Organizer Bot.**

---

## 🏗️ Architecture Overview

File Organizer Bot is built with a modern, modular architecture using Python backend and web frontend technologies.

### 🎯 Design Principles

- **Separation of Concerns**: Clear boundaries between modules
- **Cross-platform Compatibility**: Works on Windows, macOS, Linux
- **Modern UI/UX**: Web-based interface using modern standards
- **Extensibility**: Plugin-friendly architecture
- **Performance**: Efficient file operations and minimal resource usage
- **Safety First**: Multiple layers of data protection

### 📊 Technology Stack

#### Backend
- **Python 3.9+**: Core application logic
- **Eel**: Python-to-web bridge for UI communication
- **Watchdog**: Cross-platform file system monitoring
- **Pathlib**: Modern path handling
- **ConfigParser**: Configuration management
- **Threading**: Background processing

#### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with custom properties
- **Vanilla JavaScript**: No framework dependencies
- **Font Awesome**: Icon system
- **Web APIs**: File system access, local storage alternatives

#### Development Tools
- **Git**: Version control
- **Python Virtual Environments**: Dependency isolation
- **Black**: Code formatting
- **Pytest**: Testing framework

---

## 📁 Project Structure

```
file_organizer_bot/
├── main_eel.py                 # Main application entry point
├── config/
│   ├── settings.ini            # User configuration
│   └── rules.json             # Organization rules
├── core/
│   ├── __init__.py
│   ├── file_scanner.py        # File discovery and analysis
│   └── organizer.py           # File organization logic
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging system
│   └── config_manager.py      # Configuration handling
├── web/                       # Frontend assets
│   ├── index.html            # Main UI
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   └── app.js            # Frontend logic
│   └── assets/
│       └── icons/            # UI icons
├── logs/
│   └── organizer.log         # Application logs
├── tests/                     # Test suite
│   ├── test_scanner.py
│   ├── test_config.py
│   └── test_organizer.py
├── docs/                      # Documentation
│   ├── api.md
│   └── deployment.md
├── requirements.txt           # Python dependencies
├── README-USER.md            # User documentation
├── README-DEVELOPER.md       # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

---

## 🚀 Development Setup

### Prerequisites

- **Python 3.9+** (3.11+ recommended)
- **Git** for version control
- **Code Editor** (VS Code, PyCharm, etc.)
- **Modern Browser** (Chrome, Firefox, Safari, Edge)

### Local Development

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Development Dependencies**
   ```bash
   pip install pytest black flake8 mypy
   ```

5. **Run in Development Mode**
   ```bash
   python main_eel.py
   ```

### Development vs Production

#### Development Mode
- **Hot Reload**: Eel supports automatic reloading
- **Debug Logging**: Verbose output for troubleshooting
- **Dev Tools**: Browser developer tools accessible
- **Error Handling**: Detailed error messages

#### Production Mode
- **Optimized Assets**: Minified CSS/JS (future enhancement)
- **Error Handling**: User-friendly error messages
- **Performance**: Optimized for speed and resource usage
- **Logging**: Production-level logging

---

## 🧩 Core Components

### 1. File Scanner (`core/file_scanner.py`)

**Purpose**: Discovers, analyzes, and categorizes files for organization.

#### Key Classes

```python
class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}
        self.stats = {...}
    
    def scan_directories(self) -> Dict
    def _detect_duplicates(self)
    def create_organization_plan(self) -> Dict
    def execute_organization_plan(self, dry_run: bool = False) -> Dict
```

#### Core Methods

**`scan_directories()`**
- Recursively scans monitored directories
- Filters files based on safety rules
- Calculates file hashes for duplicate detection
- Returns comprehensive statistics

**`_detect_duplicates()`**
- Groups files by MD5 hash
- Implements intelligent "best file" selection
- Calculates space savings potential
- Marks files for duplicate handling

**`create_organization_plan()`**
- Applies file type rules and name patterns
- Resolves destination paths
- Handles edge cases and conflicts
- Returns organized plan structure

**`execute_organization_plan()`**
- Performs actual file movements
- Creates destination directories
- Handles naming conflicts
- Provides detailed operation logging

#### Extension Points

```python
# Custom file analysis
def _analyze_file_content(self, file_path: Path) -> Dict:
    """Override to add custom file analysis"""
    pass

# Custom duplicate detection
def _is_duplicate(self, file1: Dict, file2: Dict) -> bool:
    """Override for custom duplicate logic"""
    pass
```

### 2. Configuration Manager (`utils/config_manager.py`)

**Purpose**: Handles all application configuration and user settings.

#### Key Features

- **INI Format**: Human-readable configuration files
- **JSON Rules**: Flexible organization rule storage
- **Auto-creation**: Generates defaults on first run
- **Validation**: Ensures configuration integrity
- **Cross-platform**: Handles path differences

#### Configuration Sections

```ini
[GENERAL]
auto_organize = True
check_interval_minutes = 5
run_on_startup = False

[DIRECTORIES]
downloads_folder = /Users/username/Downloads
desktop_folder = /Users/username/Desktop
documents_folder = /Users/username/Documents

[ORGANIZATION]
handle_duplicates = move_to_folder
max_file_size_mb = 1000
min_file_age_hours = 1

[SAFETY]
backup_before_move = True
exclude_system_files = True
confirm_large_operations = True
```

#### Rules Schema

```json
{
  "file_type_rules": {
    "Documents": {
      "extensions": [".pdf", ".doc", ".docx"],
      "destination": "Documents/Files"
    }
  },
  "name_pattern_rules": {
    "Screenshots": {
      "patterns": ["screenshot", "screen shot"],
      "destination": "Pictures/Screenshots"
    }
  },
  "special_folders": {
    "create_unsure_folder": true,
    "unsure_folder_name": "Needs_Review"
  }
}
```

### 3. Logger (`utils/logger.py`)

**Purpose**: Comprehensive logging system for debugging and audit trails.

#### Features

- **Dual Output**: Console and file logging
- **Structured Logging**: JSON-compatible log entries
- **File Operations**: Special logging for file movements
- **Session Tracking**: Startup/shutdown logging
- **Cross-platform**: UTF-8 encoding for international filenames

#### Usage Examples

```python
from utils.logger import bot_logger

# Basic logging
bot_logger.info("Starting file scan")
bot_logger.error("Failed to access directory")
bot_logger.warning("Large file skipped")

# File operation logging
bot_logger.log_file_operation("MOVE", source_path, destination_path)

# Session logging
bot_logger.log_startup()
bot_logger.log_shutdown()
```

### 4. Web Interface (`web/`)

**Purpose**: Modern, responsive web-based user interface.

#### Architecture

- **SPA Design**: Single-page application with dynamic updates
- **Component-based**: Modular JavaScript classes
- **State Management**: Centralized application state
- **Real-time Updates**: WebSocket-like communication via Eel

#### Key JavaScript Classes

```javascript
class FileOrganizerApp {
    constructor() {
        this.currentStats = {...}
        this.init()
    }
    
    // Core operations
    async organizeFiles()
    async scanDirectories()
    
    // Settings management
    async loadSettings()
    async saveSettings()
    
    // UI updates
    updateStatus()
    updateStats()
    addLogEntry(type, message)
}
```

#### CSS Architecture

- **CSS Custom Properties**: Consistent theming system
- **Responsive Design**: Mobile-first approach
- **Component Styling**: Modular CSS organization
- **Animation System**: Smooth transitions and effects

```css
:root {
    /* Color system */
    --primary-color: #667eea;
    --bg-primary: #0f0f23;
    
    /* Typography */
    --font-family: 'Segoe UI', sans-serif;
    
    /* Spacing */
    --spacing-md: 1rem;
}
```

---

## 🔌 API Reference

### Eel-exposed Functions

File Organizer Bot uses Eel to expose Python functions to the web frontend.

#### Core Operations

```python
@eel.expose
def organize_files() -> Dict:
    """
    Organize files based on current rules and settings.
    
    Returns:
        Dict containing operation results:
        - files_moved: int
        - duplicates_handled: int
        - space_saved: int (bytes)
        - error: str (if any)
    """

@eel.expose
def scan_directories() -> Dict:
    """
    Scan monitored directories without organizing.
    
    Returns:
        Dict containing scan results:
        - stats: Dict with file counts
        - summary: Dict with breakdown by type
    """
```

#### Configuration

```python
@eel.expose
def get_settings() -> Dict:
    """Get all current configuration settings."""

@eel.expose
def save_settings(settings: Dict) -> Dict:
    """
    Save configuration settings.
    
    Args:
        settings: Dict with configuration sections
        
    Returns:
        Dict with success status and any errors
    """

@eel.expose
def get_monitored_directories() -> List[Dict]:
    """
    Get list of monitored directories with metadata.
    
    Returns:
        List of directory objects with:
        - path: str
        - exists: bool
        - file_count: int
    """
```

#### Custom Rules

```python
@eel.expose
def save_custom_rule(category: str, rule: Dict) -> Dict:
    """
    Save a custom organization rule.
    
    Args:
        category: Rule category name
        rule: Dict with extensions and destination
        
    Returns:
        Dict with success status
    """

@eel.expose
def delete_custom_rule(category: str) -> Dict:
    """Delete a custom organization rule."""
```

### Frontend API

#### JavaScript to Python Communication

```javascript
// Call Python function from JavaScript
const result = await eel.organize_files()();

// Handle results
if (result.error) {
    console.error('Organization failed:', result.error);
} else {
    console.log(`Organized ${result.files_moved} files`);
}
```

#### State Management

```javascript
class FileOrganizerApp {
    // Update application state
    updateStats() {
        this.currentStats.totalFiles = newCount;
        this.renderStats();
    }
    
    // Add log entries
    addLogEntry(type, message) {
        const timestamp = new Date().toLocaleTimeString();
        const entry = { timestamp, type, message };
        this.logEntries.unshift(entry);
        this.renderLog();
    }
}
```

---

## 🧪 Testing

### Test Structure

```
tests/
├── unit/
│   ├── test_file_scanner.py
│   ├── test_config_manager.py
│   └── test_logger.py
├── integration/
│   ├── test_organization_flow.py
│   └── test_settings_management.py
├── fixtures/
│   ├── sample_files/
│   └── test_configs/
└── conftest.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=core --cov=utils

# Run specific test file
pytest tests/unit/test_file_scanner.py

# Run with verbose output
pytest -v

# Run integration tests only
pytest tests/integration/
```

### Test Examples

#### Unit Tests

```python
# test_file_scanner.py
import pytest
from core.file_scanner import FileScanner
from pathlib import Path

class TestFileScanner:
    def setup_method(self):
        self.scanner = FileScanner()
    
    def test_scan_empty_directory(self, tmp_path):
        """Test scanning an empty directory."""
        result = self.scanner._scan_directory(tmp_path)
        assert result['files_found'] == 0
    
    def test_duplicate_detection(self, sample_files):
        """Test duplicate file detection."""
        # Create test files with same content
        file1 = sample_files / "test1.txt"
        file2 = sample_files / "test2.txt"
        content = "identical content"
        
        file1.write_text(content)
        file2.write_text(content)
        
        self.scanner.scanned_files = [
            self.scanner._get_file_info(file1),
            self.scanner._get_file_info(file2)
        ]
        
        self.scanner._detect_duplicates()
        assert len(self.scanner.duplicates) == 1
```

#### Integration Tests

```python
# test_organization_flow.py
import pytest
from pathlib import Path
from main_eel import bot

class TestOrganizationFlow:
    def test_full_organization_cycle(self, tmp_path):
        """Test complete organization workflow."""
        # Setup test environment
        test_dir = tmp_path / "test_files"
        test_dir.mkdir()
        
        # Create test files
        (test_dir / "document.pdf").write_text("PDF content")
        (test_dir / "image.jpg").write_bytes(b"JPG content")
        
        # Configure scanner to use test directory
        # ... configuration setup ...
        
        # Run organization
        result = bot.organize_now()
        
        # Verify results
        assert result['files_moved'] == 2
        assert not (test_dir / "document.pdf").exists()
        assert (tmp_path / "Documents" / "Files" / "document.pdf").exists()
```

### Test Fixtures

```python
# conftest.py
import pytest
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def sample_files():
    """Create temporary directory with sample files."""
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create various file types
    (temp_dir / "document.pdf").write_text("PDF content")
    (temp_dir / "image.jpg").write_bytes(b"JPG data")
    (temp_dir / "archive.zip").write_bytes(b"ZIP data")
    
    yield temp_dir
    
    # Cleanup
    shutil.rmtree(temp_dir)

@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'GENERAL': {
            'auto_organize': 'True',
            'check_interval_minutes': '5'
        },
        'ORGANIZATION': {
            'max_file_size_mb': '1000'
        }
    }
```

---

## 🎨 Frontend Development

### Component Architecture

The frontend follows a component-based architecture using vanilla JavaScript.

#### Core Components

```javascript
// Main application class
class FileOrganizerApp {
    // Component lifecycle
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    // Event handling
    bindEvents() {
        document.getElementById('organize-btn')
            .addEventListener('click', () => this.organizeFiles());
    }
}

// Modal management
class ModalManager {
    show(modalId) {
        document.getElementById(modalId).classList.add('show');
    }
    
    hide(modalId) {
        document.getElementById(modalId).classList.remove('show');
    }
}

// Settings management
class SettingsManager {
    async load() {
        const settings =)
        self.max_rule_name_length = 100
    
    def validate_settings(self, settings: Dict) -> Dict[str, List[str]]:
        """Validate user settings and return any errors."""
        errors = {}
        
        # Validate general settings
        if 'general' in settings:
            general_errors = self._validate_general_settings(settings['general'])
            if general_errors:
                errors['general'] = general_errors
        
        # Validate organization settings
        if 'organization' in settings:
            org_errors = self._validate_organization_settings(settings['organization'])
            if org_errors:
                errors['organization'] = org_errors
        
        # Validate safety settings
        if 'safety' in settings:
            safety_errors = self._validate_safety_settings(settings['safety'])
            if safety_errors:
                errors['safety'] = safety_errors
        
        return errors
    
    def _validate_general_settings(self, settings: Dict) -> List[str]:
        """Validate general settings."""
        errors = []
        
        # Validate check interval
        if 'check_interval_minutes' in settings:
            interval = settings['check_interval_minutes']
            if not isinstance(interval, int) or interval < 1 or interval > 1440:
                errors.append("Check interval must be between 1 and 1440 minutes")
        
        return errors
    
    def _validate_organization_settings(self, settings: Dict) -> List[str]:
        """Validate organization settings."""
        errors = []
        
        # Validate max file size
        if 'max_file_size_mb' in settings:
            size = settings['max_file_size_mb']
            if not isinstance(size, int) or size < 1 or size > 100000:
                errors.append("Max file size must be between 1 and 100000 MB")
        
        # Validate min file age
        if 'min_file_age_hours' in settings:
            age = settings['min_file_age_hours']
            if not isinstance(age, int) or age < 0 or age > 168:
                errors.append("Min file age must be between 0 and 168 hours")
        
        # Validate duplicate action
        if 'handle_duplicates' in settings:
            action = settings['handle_duplicates']
            valid_actions = {'move_to_folder', 'delete', 'skip'}
            if action not in valid_actions:
                errors.append(f"Invalid duplicate action. Must be one of: {valid_actions}")
        
        return errors
    
    def _validate_safety_settings(self, settings: Dict) -> List[str]:
        """Validate safety settings."""
        errors = []
        
        # All safety settings should be boolean
        boolean_settings = {
            'backup_before_move', 'exclude_system_files', 'confirm_large_operations'
        }
        
        for setting in boolean_settings:
            if setting in settings and not isinstance(settings[setting], bool):
                errors.append(f"{setting} must be a boolean value")
        
        return errors
    
    def validate_custom_rule(self, category: str, rule: Dict) -> List[str]:
        """Validate a custom organization rule."""
        errors = []
        
        # Validate category name
        if not category or len(category) > self.max_rule_name_length:
            errors.append(f"Rule name must be 1-{self.max_rule_name_length} characters")
        
        if not re.match(r'^[a-zA-Z0-9_\s-]+// Settings management
class SettingsManager {
    async load() {
        const settings = await eel.get_settings()();
        this.populateForm(settings);
    }
    
    async save(formData) {
        const result = await eel.save_settings(formData)();
        return result.success;
    }
}
```

#### State Management Pattern

```javascript
// Centralized state management
const AppState = {
    data: {
        stats: { filesOrganized: 0, spaceSaved: 0 },
        status: { running: false, autoOrganize: false },
        directories: []
    },
    
    update(path, value) {
        // Update nested state
        this.setNestedProperty(this.data, path, value);
        this.notify(path, value);
    },
    
    subscribe(path, callback) {
        // Subscribe to state changes
        if (!this.subscribers[path]) {
            this.subscribers[path] = [];
        }
        this.subscribers[path].push(callback);
    }
};
```

### CSS Architecture

#### Design System

```css
/* Design tokens */
:root {
    /* Colors - Primary Palette */
    --primary-color: #667eea;
    --primary-dark: #5a67d8;
    --secondary-color: #764ba2;
    --accent-color: #f093fb;
    
    /* Colors - Semantic */
    --success-color: #48bb78;
    --warning-color: #ed8936;
    --error-color: #f56565;
    --info-color: #4299e1;
    
    /* Typography Scale */
    --font-size-xs: 0.75rem;    /* 12px */
    --font-size-sm: 0.875rem;   /* 14px */
    --font-size-base: 1rem;     /* 16px */
    --font-size-lg: 1.125rem;   /* 18px */
    --font-size-xl: 1.25rem;    /* 20px */
    --font-size-2xl: 1.5rem;    /* 24px */
    
    /* Spacing Scale */
    --spacing-xs: 0.25rem;   /* 4px */
    --spacing-sm: 0.5rem;    /* 8px */
    --spacing-md: 1rem;      /* 16px */
    --spacing-lg: 1.5rem;    /* 24px */
    --spacing-xl: 2rem;      /* 32px */
    --spacing-2xl: 3rem;     /* 48px */
    
    /* Border Radius */
    --radius-sm: 0.375rem;   /* 6px */
    --radius-md: 0.5rem;     /* 8px */
    --radius-lg: 0.75rem;    /* 12px */
    --radius-xl: 1rem;       /* 16px */
}
```

#### Component Styling

```css
/* Card component */
.card {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow-lg);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    box-shadow: var(--shadow-xl);
    transform: translateY(-2px);
}

/* Button system */
.btn {
    display: inline-flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: var(--spacing-md) var(--spacing-lg);
    border: none;
    border-radius: var(--radius-md);
    font-size: var(--font-size-base);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    box-shadow: var(--shadow-md);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}
```

#### Animation System

```css
/* Loading animations */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

@keyframes shimmer {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

@keyframes ripple-animation {
    to {
        transform: scale(4);
        opacity: 0;
    }
}

/* Progress bar animations */
.progress-fill {
    position: relative;
    transition: width 0.5s ease;
}

.progress-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    animation: shimmer 2s infinite;
}
```

---

## 🔧 Configuration & Deployment

### Environment Configuration

#### Development Environment

```python
# dev_config.py
import os

class DevelopmentConfig:
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    EEL_PORT = 8000
    EEL_HOST = 'localhost'
    AUTO_RELOAD = True
    
    # File scanning settings
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB in dev
    SCAN_INTERVAL = 30  # 30 seconds in dev
    
    # Safety settings
    DRY_RUN_MODE = True
    CONFIRM_OPERATIONS = True
```

#### Production Environment

```python
# prod_config.py
class ProductionConfig:
    DEBUG = False
    LOG_LEVEL = 'INFO'
    EEL_PORT = 0  # Random available port
    EEL_HOST = '127.0.0.1'
    AUTO_RELOAD = False
    
    # File scanning settings
    MAX_FILE_SIZE = 1000 * 1024 * 1024  # 1GB in production
    SCAN_INTERVAL = 300  # 5 minutes in production
    
    # Safety settings
    DRY_RUN_MODE = False
    CONFIRM_OPERATIONS = True
```

### Build & Distribution

#### Creating Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed --name "FileOrganizerBot" main_eel.py

# Include web assets
pyinstaller --onefile --windowed --add-data "web;web" main_eel.py

# Advanced options
pyinstaller --onefile \
    --windowed \
    --name "FileOrganizerBot" \
    --icon "assets/icon.ico" \
    --add-data "web;web" \
    --add-data "config;config" \
    --hidden-import "watchdog.observers" \
    main_eel.py
```

#### Distribution Package Structure

```
FileOrganizerBot-v1.0.0/
├── FileOrganizerBot.exe       # Main executable
├── web/                       # Web assets
├── config/                    # Default configurations
├── docs/                      # Documentation
├── README.md                  # User guide
├── LICENSE                    # License file
└── installer/                 # Installation scripts
    ├── install.bat           # Windows installer
    ├── install.sh            # Unix installer
    └── uninstall.bat         # Windows uninstaller
```

### Docker Deployment

#### Dockerfile

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 organizer
USER organizer

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000 || exit 1

# Start application
CMD ["python", "main_eel.py"]
```

#### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  file-organizer:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
      - ./config:/app/config
      - ./logs:/app/logs
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
    restart: unless-stopped
    
  # Optional: Add monitoring
  monitoring:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
```

---

## 🔄 Contributing Guidelines

### Development Workflow

#### Git Workflow

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/file-organizer-bot.git
cd file-organizer-bot

# 2. Create feature branch
git checkout -b feature/new-feature-name

# 3. Make changes and commit
git add .
git commit -m "feat: add new feature description"

# 4. Push and create PR
git push origin feature/new-feature-name
```

#### Commit Message Convention

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance tasks

**Examples:**
```
feat(scanner): add duplicate detection algorithm
fix(ui): resolve modal close button issue
docs(readme): update installation instructions
style(css): improve button hover animations
refactor(config): simplify settings management
test(scanner): add unit tests for file filtering
chore(deps): update dependencies to latest versions
```

### Code Standards

#### Python Style Guide

```python
# Follow PEP 8 with these specifics:

# Imports
from pathlib import Path
from typing import Dict, List, Optional
import logging

# Class definitions
class FileScanner:
    """File scanning and analysis system.
    
    This class handles discovery, analysis, and categorization
    of files for organization purposes.
    """
    
    def __init__(self) -> None:
        self.scanned_files: List[Dict] = []
        self.logger = logging.getLogger(__name__)
    
    def scan_directories(self, directories: List[Path]) -> Dict:
        """Scan directories for files to organize.
        
        Args:
            directories: List of directory paths to scan
            
        Returns:
            Dictionary containing scan statistics and results
            
        Raises:
            PermissionError: If directory access is denied
            FileNotFoundError: If directory doesn't exist
        """
        pass

# Constants
MAX_FILE_SIZE_MB = 1000
DEFAULT_SCAN_INTERVAL = 300
SUPPORTED_EXTENSIONS = {'.pdf', '.doc', '.docx'}

# Type hints
def process_file(file_path: Path) -> Optional[Dict]:
    """Process a single file and return metadata."""
    pass
```

#### JavaScript Style Guide

```javascript
// Use modern ES6+ features

// Class definitions
class FileOrganizerApp {
    constructor() {
        this.state = {
            isScanning: false,
            totalFiles: 0,
            organizedFiles: 0
        };
        
        this.init();
    }
    
    /**
     * Initialize the application
     * Sets up event listeners and loads initial data
     */
    async init() {
        try {
            await this.loadConfiguration();
            this.bindEvents();
            this.startStatusPolling();
        } catch (error) {
            console.error('Failed to initialize app:', error);
        }
    }
    
    /**
     * Organize files based on current rules
     * @returns {Promise<Object>} Organization results
     */
    async organizeFiles() {
        if (this.state.isScanning) {
            throw new Error('Cannot organize while scanning');
        }
        
        this.state.isScanning = true;
        
        try {
            const result = await eel.organize_files()();
            this.updateStats(result);
            return result;
        } finally {
            this.state.isScanning = false;
        }
    }
}

// Constants
const CONFIG = {
    POLL_INTERVAL: 5000,
    MAX_LOG_ENTRIES: 100,
    ANIMATION_DURATION: 300
};

// Utility functions
const formatFileSize = (bytes) => {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;
    
    while (size >= 1024 && unitIndex < units.length - 1) {
        size /= 1024;
        unitIndex++;
    }
    
    return `${size.toFixed(1)} ${units[unitIndex]}`;
};
```

#### CSS Naming Convention

```css
/* BEM methodology */

/* Block */
.card { }

/* Element */
.card__header { }
.card__content { }
.card__footer { }

/* Modifier */
.card--large { }
.card--highlighted { }
.card__header--centered { }

/* State */
.card.is-loading { }
.card.is-active { }
.card.is-disabled { }

/* Utility classes */
.u-margin-bottom-lg { }
.u-text-center { }
.u-hidden { }
```

### Testing Requirements

#### Test Coverage

- **Minimum 80% code coverage** for new features
- **Unit tests** for all core functionality
- **Integration tests** for critical workflows
- **E2E tests** for user-facing features

#### Test Categories

```python
# Unit tests - Fast, isolated
def test_file_hash_calculation():
    """Test MD5 hash calculation accuracy."""
    pass

# Integration tests - Multiple components
def test_scan_and_organize_workflow():
    """Test complete scan-to-organize workflow."""
    pass

# Performance tests - Speed and memory
def test_large_directory_scan_performance():
    """Test scanning performance with 10k+ files."""
    pass

# Security tests - Safety and permissions
def test_system_file_exclusion():
    """Test that system files are never touched."""
    pass
```

### Documentation Requirements

#### Code Documentation

```python
def organize_files(directories: List[Path], 
                  rules: Dict, 
                  dry_run: bool = False) -> Dict:
    """Organize files according to specified rules.
    
    This function scans the provided directories and organizes files
    based on the given rules. It can run in dry-run mode for testing.
    
    Args:
        directories: List of directory paths to scan
        rules: Dictionary containing organization rules
        dry_run: If True, only simulate organization without moving files
        
    Returns:
        Dictionary containing:
            - files_moved: Number of files organized
            - files_skipped: Number of files skipped
            - errors: List of any errors encountered
            - space_saved: Bytes of space saved from duplicate handling
            
    Raises:
        ValueError: If directories list is empty
        PermissionError: If insufficient permissions for file operations
        
    Example:
        >>> rules = {"Documents": {"extensions": [".pdf"]}}
        >>> result = organize_files([Path("/Downloads")], rules, dry_run=True)
        >>> print(f"Would move {result['files_moved']} files")
    """
    pass
```

#### API Documentation

Use OpenAPI/Swagger format for API endpoints:

```yaml
# api-docs.yaml
openapi: 3.0.0
info:
  title: File Organizer Bot API
  version: 1.0.0
  description: Internal API for file organization operations

paths:
  /api/organize:
    post:
      summary: Organize files
      description: Organize files based on current rules and settings
      responses:
        '200':
          description: Organization completed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  files_moved:
                    type: integer
                    description: Number of files organized
                  space_saved:
                    type: integer
                    description: Bytes of space saved
```

---

## 🐛 Debugging & Troubleshooting

### Development Debugging

#### Python Debugging

```python
# Debug logging
import logging

# Enable debug mode
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Debug specific components
logger.debug(f"Scanning directory: {directory}")
logger.debug(f"Found {len(files)} files")
logger.debug(f"Organization plan: {plan}")

# Performance debugging
import time
import cProfile

def profile_function():
    start_time = time.time()
    # ... function code ...
    end_time = time.time()
    logger.info(f"Function took {end_time - start_time:.2f} seconds")

# Memory debugging
import tracemalloc

tracemalloc.start()
# ... code to profile ...
current, peak = tracemalloc.get_traced_memory()
print(f"Current memory usage: {current / 1024 / 1024:.1f} MB")
print(f"Peak memory usage: {peak / 1024 / 1024:.1f} MB")
tracemalloc.stop()
```

#### Frontend Debugging

```javascript
// Enable verbose logging
const DEBUG = true;

const logger = {
    debug: (...args) => DEBUG && console.log('[DEBUG]', ...args),
    info: (...args) => console.log('[INFO]', ...args),
    warn: (...args) => console.warn('[WARN]', ...args),
    error: (...args) => console.error('[ERROR]', ...args)
};

// Debug Eel communication
eel.set_host('ws://localhost:8000');

// Monitor all Eel calls
const originalEel = window.eel;
window.eel = new Proxy(originalEel, {
    get(target, prop) {
        if (typeof target[prop] === 'function') {
            return (...args) => {
                logger.debug(`Calling eel.${prop}`, args);
                const result = target[prop](...args);
                if (result instanceof Promise) {
                    return result.then(res => {
                        logger.debug(`eel.${prop} result:`, res);
                        return res;
                    });
                }
                return result;
            };
        }
        return target[prop];
    }
});
```

### Common Issues & Solutions

#### Performance Issues

**Issue**: Slow file scanning
```python
# Solution: Implement caching and batch processing
class OptimizedFileScanner:
    def __init__(self):
        self.file_cache = {}
        self.batch_size = 100
    
    def scan_with_cache(self, directory):
        cache_key = f"{directory}:{directory.stat().st_mtime}"
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        # Batch process files
        files = list(directory.iterdir())
        for i in range(0, len(files), self.batch_size):
            batch = files[i:i + self.batch_size]
            self.process_batch(batch)
```

**Issue**: Memory usage with large directories
```python
# Solution: Use generators and streaming
def scan_large_directory(directory):
    """Scan directory using generator to reduce memory usage."""
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            yield process_file(file_path)
            # Process one file at a time instead of loading all into memory
```

#### UI Responsiveness

**Issue**: UI freezing during operations
```javascript
// Solution: Use Web Workers for heavy operations
class WorkerManager {
    async organizeFiles() {
        return new Promise((resolve, reject) => {
            const worker = new Worker('js/organizer-worker.js');
            
            worker.postMessage({ command: 'organize' });
            
            worker.onmessage = (event) => {
                const { type, data } = event.data;
                
                if (type === 'progress') {
                    this.updateProgress(data.progress);
                } else if (type === 'complete') {
                    worker.terminate();
                    resolve(data);
                } else if (type === 'error') {
                    worker.terminate();
                    reject(new Error(data.message));
                }
            };
        });
    }
}
```

#### Cross-platform Issues

**Issue**: Path handling differences
```python
# Solution: Always use pathlib
from pathlib import Path
import os

def normalize_path(path_str):
    """Normalize path for cross-platform compatibility."""
    path = Path(path_str)
    
    # Handle Windows drive letters
    if os.name == 'nt' and len(str(path)) > 1 and str(path)[1] == ':':
        return path.resolve()
    
    # Handle Unix-style paths
    return path.expanduser().resolve()
```

### Monitoring & Metrics

#### Application Metrics

```python
# metrics.py
import time
from collections import defaultdict, deque
from typing import Dict, List

class MetricsCollector:
    def __init__(self):
        self.counters = defaultdict(int)
        self.timers = defaultdict(list)
        self.gauges = {}
    
    def increment(self, metric: str, value: int = 1):
        """Increment a counter metric."""
        self.counters[metric] += value
    
    def time_operation(self, metric: str):
        """Context manager for timing operations."""
        return TimerContext(self, metric)
    
    def set_gauge(self, metric: str, value: float):
        """Set a gauge metric value."""
        self.gauges[metric] = value
    
    def get_metrics(self) -> Dict:
        """Get all current metrics."""
        return {
            'counters': dict(self.counters),
            'timers': {k: {
                'count': len(v),
                'avg': sum(v) / len(v) if v else 0,
                'min': min(v) if v else 0,
                'max': max(v) if v else 0
            } for k, v in self.timers.items()},
            'gauges': self.gauges.copy()
        }

class TimerContext:
    def __init__(self, collector: MetricsCollector, metric: str):
        self.collector = collector
        self.metric = metric
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start_time
        self.collector.timers[self.metric].append(duration)

# Usage
metrics = MetricsCollector()

def scan_directories():
    with metrics.time_operation('scan_duration'):
        # ... scanning logic ...
        metrics.increment('files_scanned', files_found)
        metrics.set_gauge('scan_progress', progress_percentage)
```

#### Health Checks

```python
# health.py
from typing import Dict, List
import psutil
import time

class HealthChecker:
    def __init__(self):
        self.checks = []
        self.last_check = 0
        self.check_interval = 30  # seconds
    
    def add_check(self, name: str, check_func):
        """Add a health check function."""
        self.checks.append((name, check_func))
    
    def run_checks(self) -> Dict:
        """Run all health checks."""
        now = time.time()
        if now - self.last_check < self.check_interval:
            return self.cached_results
        
        results = {}
        overall_healthy = True
        
        for name, check_func in self.checks:
            try:
                result = check_func()
                results[name] = {
                    'status': 'healthy' if result else 'unhealthy',
                    'timestamp': now
                }
                if not result:
                    overall_healthy = False
            except Exception as e:
                results[name] = {
                    'status': 'error',
                    'error': str(e),
                    'timestamp': now
                }
                overall_healthy = False
        
        results['overall'] = {
            'status': 'healthy' if overall_healthy else 'unhealthy',
            'timestamp': now
        }
        
        self.cached_results = results
        self.last_check = now
        return results

# Health check functions
def check_disk_space():
    """Check if sufficient disk space is available."""
    usage = psutil.disk_usage('/')
    free_percent = (usage.free / usage.total) * 100
    return free_percent > 10  # At least 10% free space

def check_memory_usage():
    """Check if memory usage is reasonable."""
    memory = psutil.virtual_memory()
    return memory.percent < 90  # Less than 90% memory usage

def check_file_permissions():
    """Check if we can access monitored directories."""
    from utils.config_manager import config_manager
    directories = config_manager.get_directories_to_monitor()
    
    for directory in directories:
        if not directory.exists():
            return False
        if not os.access(directory, os.R_OK | os.W_OK):
            return False
    
    return True

# Setup health checker
health_checker = HealthChecker()
health_checker.add_check('disk_space', check_disk_space)
health_checker.add_check('memory_usage', check_memory_usage)
health_checker.add_check('file_permissions', check_file_permissions)
```

---

## 🚀 Performance Optimization

### Backend Optimization

#### File I/O Optimization

```python
import asyncio
import aiofiles
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

class AsyncFileScanner:
    def __init__(self, max_workers=4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def scan_directory_async(self, directory: Path):
        """Asynchronously scan directory for better performance."""
        loop = asyncio.get_event_loop()
        
        # Get file list in thread pool to avoid blocking
        files = await loop.run_in_executor(
            self.executor, 
            lambda: list(directory.rglob('*'))
        )
        
        # Process files concurrently
        tasks = []
        for file_path in files:
            if file_path.is_file():
                task = self.process_file_async(file_path)
                tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in results if not isinstance(r, Exception)]
    
    async def process_file_async(self, file_path: Path):
        """Process file asynchronously."""
        loop = asyncio.get_event_loop()
        
        # Get file stats in thread pool
        stats = await loop.run_in_executor(
            self.executor,
            lambda: file_path.stat()
        )
        
        # Calculate hash for small files only
        if stats.st_size < 10 * 1024 * 1024:  # 10MB
            file_hash = await self.calculate_hash_async(file_path)
        else:
            file_hash = None
        
        return {
            'path': file_path,
            'size': stats.st_size,
            'modified': stats.st_mtime,
            'hash': file_hash
        }
    
    async def calculate_hash_async(self, file_path: Path):
        """Calculate file hash asynchronously."""
        import hashlib
        
        hash_md5 = hashlib.md5()
        
        async with aiofiles.open(file_path, 'rb') as f:
            while chunk := await f.read(8192):
                hash_md5.update(chunk)
        
        return hash_md5.hexdigest()
```

#### Memory Management

```python
import gc
import weakref
from typing import Iterator

class MemoryEfficientScanner:
    def __init__(self):
        self.file_cache = weakref.WeakValueDictionary()
    
    def scan_with_memory_management(self, directory: Path) -> Iterator[Dict]:
        """Scan files with automatic memory management."""
        processed_count = 0
        
        for file_path in directory.rglob('*'):
            if file_path.is_file():
                file_info = self.process_file(file_path)
                yield file_info
                
                processed_count += 1
                
                # Force garbage collection every 1000 files
                if processed_count % 1000 == 0:
                    gc.collect()
    
    def get_file_info_cached(self, file_path: Path) -> Dict:
        """Get file info with caching based on modification time."""
        stat_info = file_path.stat()
        cache_key = f"{file_path}:{stat_info.st_mtime}"
        
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        file_info = self.process_file(file_path)
        self.file_cache[cache_key] = file_info
        return file_info
```

### Frontend Optimization

#### Virtual Scrolling for Large Lists

```javascript
class VirtualScrollList {
    constructor(container, itemHeight, renderItem) {
        this.container = container;
        this.itemHeight = itemHeight;
        this.renderItem = renderItem;
        this.items = [];
        this.visibleItems = new Map();
        
        this.init();
    }
    
    init() {
        this.container.addEventListener('scroll', () => this.handleScroll());
        this.updateVisibleItems();
    }
    
    setItems(items) {
        this.items = items;
        this.container.style.height = `${items.length * this.itemHeight}px`;
        this.updateVisibleItems();
    }
    
    handleScroll() {
        requestAnimationFrame(() => this.updateVisibleItems());
    }
    
    updateVisibleItems() {
        const scrollTop = this.container.scrollTop;
        const containerHeight = this.container.clientHeight;
        
        const startIndex = Math.floor(scrollTop / this.itemHeight);
        const endIndex = Math.min(
            startIndex + Math.ceil(containerHeight / this.itemHeight) + 1,
            this.items.length
        );
        
        // Remove items that are no longer visible
        for (const [index, element] of this.visibleItems) {
            if (index < startIndex || index >= endIndex) {
                element.remove();
                this.visibleItems.delete(index);
            }
        }
        
        // Add new visible items
        for (let i = startIndex; i < endIndex; i++) {
            if (!this.visibleItems.has(i)) {
                const element = this.renderItem(this.items[i], i);
                element.style.position = 'absolute';
                element.style.top = `${i * this.itemHeight}px# File Organizer Bot - Developer Guide

![Developer Guide](assets/dev-banner.png)

**Complete technical documentation for developers contributing to or extending File Organizer Bot.**

---

## 🏗️ Architecture Overview

File Organizer Bot is built with a modern, modular architecture using Python backend and web frontend technologies.

### 🎯 Design Principles

- **Separation of Concerns**: Clear boundaries between modules
- **Cross-platform Compatibility**: Works on Windows, macOS, Linux
- **Modern UI/UX**: Web-based interface using modern standards
- **Extensibility**: Plugin-friendly architecture
- **Performance**: Efficient file operations and minimal resource usage
- **Safety First**: Multiple layers of data protection

### 📊 Technology Stack

#### Backend
- **Python 3.9+**: Core application logic
- **Eel**: Python-to-web bridge for UI communication
- **Watchdog**: Cross-platform file system monitoring
- **Pathlib**: Modern path handling
- **ConfigParser**: Configuration management
- **Threading**: Background processing

#### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with custom properties
- **Vanilla JavaScript**: No framework dependencies
- **Font Awesome**: Icon system
- **Web APIs**: File system access, local storage alternatives

#### Development Tools
- **Git**: Version control
- **Python Virtual Environments**: Dependency isolation
- **Black**: Code formatting
- **Pytest**: Testing framework

---

## 📁 Project Structure

```
file_organizer_bot/
├── main_eel.py                 # Main application entry point
├── config/
│   ├── settings.ini            # User configuration
│   └── rules.json             # Organization rules
├── core/
│   ├── __init__.py
│   ├── file_scanner.py        # File discovery and analysis
│   └── organizer.py           # File organization logic
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging system
│   └── config_manager.py      # Configuration handling
├── web/                       # Frontend assets
│   ├── index.html            # Main UI
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   └── app.js            # Frontend logic
│   └── assets/
│       └── icons/            # UI icons
├── logs/
│   └── organizer.log         # Application logs
├── tests/                     # Test suite
│   ├── test_scanner.py
│   ├── test_config.py
│   └── test_organizer.py
├── docs/                      # Documentation
│   ├── api.md
│   └── deployment.md
├── requirements.txt           # Python dependencies
├── README-USER.md            # User documentation
├── README-DEVELOPER.md       # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

---

## 🚀 Development Setup

### Prerequisites

- **Python 3.9+** (3.11+ recommended)
- **Git** for version control
- **Code Editor** (VS Code, PyCharm, etc.)
- **Modern Browser** (Chrome, Firefox, Safari, Edge)

### Local Development

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Development Dependencies**
   ```bash
   pip install pytest black flake8 mypy
   ```

5. **Run in Development Mode**
   ```bash
   python main_eel.py
   ```

### Development vs Production

#### Development Mode
- **Hot Reload**: Eel supports automatic reloading
- **Debug Logging**: Verbose output for troubleshooting
- **Dev Tools**: Browser developer tools accessible
- **Error Handling**: Detailed error messages

#### Production Mode
- **Optimized Assets**: Minified CSS/JS (future enhancement)
- **Error Handling**: User-friendly error messages
- **Performance**: Optimized for speed and resource usage
- **Logging**: Production-level logging

---

## 🧩 Core Components

### 1. File Scanner (`core/file_scanner.py`)

**Purpose**: Discovers, analyzes, and categorizes files for organization.

#### Key Classes

```python
class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}
        self.stats = {...}
    
    def scan_directories(self) -> Dict
    def _detect_duplicates(self)
    def create_organization_plan(self) -> Dict
    def execute_organization_plan(self, dry_run: bool = False) -> Dict
```

#### Core Methods

**`scan_directories()`**
- Recursively scans monitored directories
- Filters files based on safety rules
- Calculates file hashes for duplicate detection
- Returns comprehensive statistics

**`_detect_duplicates()`**
- Groups files by MD5 hash
- Implements intelligent "best file" selection
- Calculates space savings potential
- Marks files for duplicate handling

**`create_organization_plan()`**
- Applies file type rules and name patterns
- Resolves destination paths
- Handles edge cases and conflicts
- Returns organized plan structure

**`execute_organization_plan()`**
- Performs actual file movements
- Creates destination directories
- Handles naming conflicts
- Provides detailed operation logging

#### Extension Points

```python
# Custom file analysis
def _analyze_file_content(self, file_path: Path) -> Dict:
    """Override to add custom file analysis"""
    pass

# Custom duplicate detection
def _is_duplicate(self, file1: Dict, file2: Dict) -> bool:
    """Override for custom duplicate logic"""
    pass
```

### 2. Configuration Manager (`utils/config_manager.py`)

**Purpose**: Handles all application configuration and user settings.

#### Key Features

- **INI Format**: Human-readable configuration files
- **JSON Rules**: Flexible organization rule storage
- **Auto-creation**: Generates defaults on first run
- **Validation**: Ensures configuration integrity
- **Cross-platform**: Handles path differences

#### Configuration Sections

```ini
[GENERAL]
auto_organize = True
check_interval_minutes = 5
run_on_startup = False

[DIRECTORIES]
downloads_folder = /Users/username/Downloads
desktop_folder = /Users/username/Desktop
documents_folder = /Users/username/Documents

[ORGANIZATION]
handle_duplicates = move_to_folder
max_file_size_mb = 1000
min_file_age_hours = 1

[SAFETY]
backup_before_move = True
exclude_system_files = True
confirm_large_operations = True
```

#### Rules Schema

```json
{
  "file_type_rules": {
    "Documents": {
      "extensions": [".pdf", ".doc", ".docx"],
      "destination": "Documents/Files"
    }
  },
  "name_pattern_rules": {
    "Screenshots": {
      "patterns": ["screenshot", "screen shot"],
      "destination": "Pictures/Screenshots"
    }
  },
  "special_folders": {
    "create_unsure_folder": true,
    "unsure_folder_name": "Needs_Review"
  }
}
```

### 3. Logger (`utils/logger.py`)

**Purpose**: Comprehensive logging system for debugging and audit trails.

#### Features

- **Dual Output**: Console and file logging
- **Structured Logging**: JSON-compatible log entries
- **File Operations**: Special logging for file movements
- **Session Tracking**: Startup/shutdown logging
- **Cross-platform**: UTF-8 encoding for international filenames

#### Usage Examples

```python
from utils.logger import bot_logger

# Basic logging
bot_logger.info("Starting file scan")
bot_logger.error("Failed to access directory")
bot_logger.warning("Large file skipped")

# File operation logging
bot_logger.log_file_operation("MOVE", source_path, destination_path)

# Session logging
bot_logger.log_startup()
bot_logger.log_shutdown()
```

### 4. Web Interface (`web/`)

**Purpose**: Modern, responsive web-based user interface.

#### Architecture

- **SPA Design**: Single-page application with dynamic updates
- **Component-based**: Modular JavaScript classes
- **State Management**: Centralized application state
- **Real-time Updates**: WebSocket-like communication via Eel

#### Key JavaScript Classes

```javascript
class FileOrganizerApp {
    constructor() {
        this.currentStats = {...}
        this.init()
    }
    
    // Core operations
    async organizeFiles()
    async scanDirectories()
    
    // Settings management
    async loadSettings()
    async saveSettings()
    
    // UI updates
    updateStatus()
    updateStats()
    addLogEntry(type, message)
}
```

#### CSS Architecture

- **CSS Custom Properties**: Consistent theming system
- **Responsive Design**: Mobile-first approach
- **Component Styling**: Modular CSS organization
- **Animation System**: Smooth transitions and effects

```css
:root {
    /* Color system */
    --primary-color: #667eea;
    --bg-primary: #0f0f23;
    
    /* Typography */
    --font-family: 'Segoe UI', sans-serif;
    
    /* Spacing */
    --spacing-md: 1rem;
}
```

---

## 🔌 API Reference

### Eel-exposed Functions

File Organizer Bot uses Eel to expose Python functions to the web frontend.

#### Core Operations

```python
@eel.expose
def organize_files() -> Dict:
    """
    Organize files based on current rules and settings.
    
    Returns:
        Dict containing operation results:
        - files_moved: int
        - duplicates_handled: int
        - space_saved: int (bytes)
        - error: str (if any)
    """

@eel.expose
def scan_directories() -> Dict:
    """
    Scan monitored directories without organizing.
    
    Returns:
        Dict containing scan results:
        - stats: Dict with file counts
        - summary: Dict with breakdown by type
    """
```

#### Configuration

```python
@eel.expose
def get_settings() -> Dict:
    """Get all current configuration settings."""

@eel.expose
def save_settings(settings: Dict) -> Dict:
    """
    Save configuration settings.
    
    Args:
        settings: Dict with configuration sections
        
    Returns:
        Dict with success status and any errors
    """

@eel.expose
def get_monitored_directories() -> List[Dict]:
    """
    Get list of monitored directories with metadata.
    
    Returns:
        List of directory objects with:
        - path: str
        - exists: bool
        - file_count: int
    """
```

#### Custom Rules

```python
@eel.expose
def save_custom_rule(category: str, rule: Dict) -> Dict:
    """
    Save a custom organization rule.
    
    Args:
        category: Rule category name
        rule: Dict with extensions and destination
        
    Returns:
        Dict with success status
    """

@eel.expose
def delete_custom_rule(category: str) -> Dict:
    """Delete a custom organization rule."""
```

### Frontend API

#### JavaScript to Python Communication

```javascript
// Call Python function from JavaScript
const result = await eel.organize_files()();

// Handle results
if (result.error) {
    console.error('Organization failed:', result.error);
} else {
    console.log(`Organized ${result.files_moved} files`);
}
```

#### State Management

```javascript
class FileOrganizerApp {
    // Update application state
    updateStats() {
        this.currentStats.totalFiles = newCount;
        this.renderStats();
    }
    
    // Add log entries
    addLogEntry(type, message) {
        const timestamp = new Date().toLocaleTimeString();
        const entry = { timestamp, type, message };
        this.logEntries.unshift(entry);
        this.renderLog();
    }
}
```

---

## 🧪 Testing

### Test Structure

```
tests/
├── unit/
│   ├── test_file_scanner.py
│   ├── test_config_manager.py
│   └── test_logger.py
├── integration/
│   ├── test_organization_flow.py
│   └── test_settings_management.py
├── fixtures/
│   ├── sample_files/
│   └── test_configs/
└── conftest.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=core --cov=utils

# Run specific test file
pytest tests/unit/test_file_scanner.py

# Run with verbose output
pytest -v

# Run integration tests only
pytest tests/integration/
```

### Test Examples

#### Unit Tests

```python
# test_file_scanner.py
import pytest
from core.file_scanner import FileScanner
from pathlib import Path

class TestFileScanner:
    def setup_method(self):
        self.scanner = FileScanner()
    
    def test_scan_empty_directory(self, tmp_path):
        """Test scanning an empty directory."""
        result = self.scanner._scan_directory(tmp_path)
        assert result['files_found'] == 0
    
    def test_duplicate_detection(self, sample_files):
        """Test duplicate file detection."""
        # Create test files with same content
        file1 = sample_files / "test1.txt"
        file2 = sample_files / "test2.txt"
        content = "identical content"
        
        file1.write_text(content)
        file2.write_text(content)
        
        self.scanner.scanned_files = [
            self.scanner._get_file_info(file1),
            self.scanner._get_file_info(file2)
        ]
        
        self.scanner._detect_duplicates()
        assert len(self.scanner.duplicates) == 1
```

#### Integration Tests

```python
# test_organization_flow.py
import pytest
from pathlib import Path
from main_eel import bot

class TestOrganizationFlow:
    def test_full_organization_cycle(self, tmp_path):
        """Test complete organization workflow."""
        # Setup test environment
        test_dir = tmp_path / "test_files"
        test_dir.mkdir()
        
        # Create test files
        (test_dir / "document.pdf").write_text("PDF content")
        (test_dir / "image.jpg").write_bytes(b"JPG content")
        
        # Configure scanner to use test directory
        # ... configuration setup ...
        
        # Run organization
        result = bot.organize_now()
        
        # Verify results
        assert result['files_moved'] == 2
        assert not (test_dir / "document.pdf").exists()
        assert (tmp_path / "Documents" / "Files" / "document.pdf").exists()
```

### Test Fixtures

```python
# conftest.py
import pytest
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def sample_files():
    """Create temporary directory with sample files."""
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create various file types
    (temp_dir / "document.pdf").write_text("PDF content")
    (temp_dir / "image.jpg").write_bytes(b"JPG data")
    (temp_dir / "archive.zip").write_bytes(b"ZIP data")
    
    yield temp_dir
    
    # Cleanup
    shutil.rmtree(temp_dir)

@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'GENERAL': {
            'auto_organize': 'True',
            'check_interval_minutes': '5'
        },
        'ORGANIZATION': {
            'max_file_size_mb': '1000'
        }
    }
```

---

## 🎨 Frontend Development

### Component Architecture

The frontend follows a component-based architecture using vanilla JavaScript.

#### Core Components

```javascript
// Main application class
class FileOrganizerApp {
    // Component lifecycle
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    // Event handling
    bindEvents() {
        document.getElementById('organize-btn')
            .addEventListener('click', () => this.organizeFiles());
    }
}

// Modal management
class ModalManager {
    show(modalId) {
        document.getElementById(modalId).classList.add('show');
    }
    
    hide(modalId) {
        document.getElementById(modalId).classList.remove('show');
    }
}

// Settings management
class SettingsManager {
    async load() {
        const settings =, category):
            errors.append("Rule name contains invalid characters")
        
        # Validate extensions
        if 'extensions' not in rule:
            errors.append("Rule must include extensions")
        else:
            extensions = rule['extensions']
            if not isinstance(extensions, list) or not extensions:
                errors.append("Extensions must be a non-empty list")
            else:
                for ext in extensions:
                    if not isinstance(ext, str):
                        errors.append("All extensions must be strings")
                    elif not self.valid_extensions.match(ext):
                        errors.append(f"Invalid extension format: {ext}")
        
        # Validate destination
        if 'destination' not in rule:
            errors.append("Rule must include destination")
        else:
            destination = rule['destination']
            if not isinstance(destination, str) or not destination:
                errors.append("Destination must be a non-empty string")
            elif len(destination) > self.max_path_length:
                errors.append(f"Destination path too long (max {self.max_path_length} characters)")
        
        return errors
    
    def validate_directory_path(self, path: str) -> List[str]:
        """Validate a directory path."""
        errors = []
        
        if not path:
            errors.append("Path cannot be empty")
            return errors
        
        try:
            path_obj = Path(path)
            
            # Check path length
            if len(str(path_obj)) > self.max_path_length:
                errors.append(f"Path too long (max {self.max_path_length} characters)")
            
            # Check if path exists
            if not path_obj.exists():
                errors.append("Path does not exist")
            elif not path_obj.is_dir():
                errors.append("Path is not a directory")
            
            # Check permissions
            if not os.access(path_obj, os.R_OK):
                errors.append("No read permission for directory")
            if not os.access(path_obj, os.W_OK):
                errors.append("No write permission for directory")
            
            # Check if it's a protected directory
            if security_manager.is_in_protected_directory(path_obj):
                errors.append("Cannot monitor protected system directory")
        
        except Exception as e:
            errors.append(f"Invalid path: {e}")
        
        return errors

# Global validator instance
config_validator = ConfigValidator()
```

### Web Interface Security

#### Frontend Security Measures

```javascript
// security.js - Frontend security utilities

class SecurityUtils {
    static sanitizeHTML(str) {
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    }
    
    static validateFileExtension(filename) {
        const allowedExtensions = /\.(txt|pdf|doc|docx|jpg|jpeg|png|gif|mp4|mp3|zip)$/i;
        return allowedExtensions.test(filename);
    }
    
    static sanitizeFilePath(path) {
        // Remove dangerous characters and sequences
        return path
            .replace(/\.\./g, '')  // Remove parent directory references
            .replace(/[<>:"|?*]/g, '')  // Remove invalid filename characters
            .trim();
    }
    
    static validateInputLength(input, maxLength = 1000) {
        return input && input.length <= maxLength;
    }
    
    static isValidRuleName(name) {
        // Only allow alphanumeric, spaces, hyphens, and underscores
        return /^[a-zA-Z0-9\s\-_]+$/.test(name) && name.length <= 100;
    }
    
    static rateLimitCheck(action, limit = 10, window = 60000) {
        // Simple client-side rate limiting
        const now = Date.now();
        const key = `rateLimit_${action}`;
        
        let attempts = JSON.parse(localStorage.getItem(key) || '[]');
        attempts = attempts.filter(time => now - time < window);
        
        if (attempts.length >= limit) {
            return false;
        }
        
        attempts.push(now);
        localStorage.setItem(key, JSON.stringify(attempts));
        return true;
    }
}

// Input validation for forms
class FormValidator {
    static validateSettingsForm(formData) {
        const errors = [];
        
        // Validate check interval
        const interval = parseInt(formData.checkInterval);
        if (isNaN(interval) || interval < 1 || interval > 1440) {
            errors.push('Check interval must be between 1 and 1440 minutes');
        }
        
        // Validate max file size
        const maxSize = parseInt(formData.maxFileSize);
        if (isNaN(maxSize) || maxSize < 1 || maxSize > 100000) {
            errors.push('Max file size must be between 1 and 100000 MB');
        }
        
        return errors;
    }
    
    static validateCustomRule(ruleData) {
        const errors = [];
        
        // Validate rule name
        if (!ruleData.name || !SecurityUtils.isValidRuleName(ruleData.name)) {
            errors.push('Rule name must contain only letters, numbers, spaces, hyphens, and underscores');
        }
        
        // Validate extensions
        if (!ruleData.extensions || ruleData.extensions.length === 0) {
            errors.push('At least one file extension is required');
        } else {
            const invalidExt = ruleData.extensions.find(ext => !/^\.[a-zA-Z0-9]+$/.test(ext));
            if (invalidExt) {
                errors.push(`Invalid file extension: ${invalidExt}`);
            }
        }
        
        // Validate destination
        if (!ruleData.destination || ruleData.destination.length > 260) {
            errors.push('Destination path is required and must be less than 260 characters');
        }
        
        return errors;
    }
}
```

---

## 📚 API Documentation

### REST API Endpoints

Although File Organizer Bot primarily uses Eel for communication, here's the conceptual REST API structure for future reference:

```yaml
# api-spec.yaml
openapi: 3.0.0
info:
  title: File Organizer Bot API
  version: 1.0.0
  description: Internal API for file organization operations

servers:
  - url: http://localhost:8000/api
    description: Local development server

paths:
  /status:
    get:
      summary: Get application status
      responses:
        '200':
          description: Current application status
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/StatusResponse'

  /scan:
    post:
      summary: Scan directories for files
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ScanRequest'
      responses:
        '200':
          description: Scan completed successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ScanResponse'

  /organize:
    post:
      summary: Organize files
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/OrganizeRequest'
      responses:
        '200':
          description: Organization completed successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrganizeResponse'

  /settings:
    get:
      summary: Get current settings
      responses:
        '200':
          description: Current application settings
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SettingsResponse'
    
    put:
      summary: Update settings
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SettingsRequest'
      responses:
        '200':
          description: Settings updated successfully

components:
  schemas:
    StatusResponse:
      type: object
      properties:
        running:
          type: boolean
        auto_organize:
          type: boolean
        monitored_directories:
          type: integer
        background_active:
          type: boolean
        uptime:
          type: number
          format: float

    ScanRequest:
      type: object
      properties:
        directories:
          type: array
          items:
            type: string
        include_duplicates:
          type: boolean
          default: true

    ScanResponse:
      type: object
      properties:
        files_found:
          type: integer
        duplicates_found:
          type: integer
        total_size:
          type: integer
          format: int64
        files_by_type:
          type: object
          additionalProperties:
            type: integer
        scan_duration:
          type: number
          format: float

    OrganizeRequest:
      type: object
      properties:
        dry_run:
          type: boolean
          default: false
        confirm_large_operations:
          type: boolean
          default: true

    OrganizeResponse:
      type: object
      properties:
        files_moved:
          type: integer
        duplicates_handled:
          type: integer
        space_saved:
          type: integer
          format: int64
        directories_created:
          type: integer
        errors:
          type: array
          items:
            type: string
        operation_duration:
          type: number
          format: float

    SettingsRequest:
      type: object
      properties:
        general:
          $ref: '#/components/schemas/GeneralSettings'
        organization:
          $ref: '#/components/schemas/OrganizationSettings'
        safety:
          $ref: '#/components/schemas/SafetySettings'

    GeneralSettings:
      type: object
      properties:
        auto_organize:
          type: boolean
        check_interval_minutes:
          type: integer
          minimum: 1
          maximum: 1440
        run_on_startup:
          type: boolean

    OrganizationSettings:
      type: object
      properties:
        handle_duplicates:
          type: string
          enum: [move_to_folder, delete, skip]
        max_file_size_mb:
          type: integer
          minimum: 1
          maximum: 100000
        min_file_age_hours:
          type: integer
          minimum: 0
          maximum:// Settings management
class SettingsManager {
    async load() {
        const settings = await eel.get_settings()();
        this.populateForm(settings);
    }
    
    async save(formData) {
        const result = await eel.save_settings(formData)();
        return result.success;
    }
}
```

#### State Management Pattern

```javascript
// Centralized state management
const AppState = {
    data: {
        stats: { filesOrganized: 0, spaceSaved: 0 },
        status: { running: false, autoOrganize: false },
        directories: []
    },
    
    update(path, value) {
        // Update nested state
        this.setNestedProperty(this.data, path, value);
        this.notify(path, value);
    },
    
    subscribe(path, callback) {
        // Subscribe to state changes
        if (!this.subscribers[path]) {
            this.subscribers[path] = [];
        }
        this.subscribers[path].push(callback);
    }
};
```

### CSS Architecture

#### Design System

```css
/* Design tokens */
:root {
    /* Colors - Primary Palette */
    --primary-color: #667eea;
    --primary-dark: #5a67d8;
    --secondary-color: #764ba2;
    --accent-color: #f093fb;
    
    /* Colors - Semantic */
    --success-color: #48bb78;
    --warning-color: #ed8936;
    --error-color: #f56565;
    --info-color: #4299e1;
    
    /* Typography Scale */
    --font-size-xs: 0.75rem;    /* 12px */
    --font-size-sm: 0.875rem;   /* 14px */
    --font-size-base: 1rem;     /* 16px */
    --font-size-lg: 1.125rem;   /* 18px */
    --font-size-xl: 1.25rem;    /* 20px */
    --font-size-2xl: 1.5rem;    /* 24px */
    
    /* Spacing Scale */
    --spacing-xs: 0.25rem;   /* 4px */
    --spacing-sm: 0.5rem;    /* 8px */
    --spacing-md: 1rem;      /* 16px */
    --spacing-lg: 1.5rem;    /* 24px */
    --spacing-xl: 2rem;      /* 32px */
    --spacing-2xl: 3rem;     /* 48px */
    
    /* Border Radius */
    --radius-sm: 0.375rem;   /* 6px */
    --radius-md: 0.5rem;     /* 8px */
    --radius-lg: 0.75rem;    /* 12px */
    --radius-xl: 1rem;       /* 16px */
}
```

#### Component Styling

```css
/* Card component */
.card {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow-lg);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    box-shadow: var(--shadow-xl);
    transform: translateY(-2px);
}

/* Button system */
.btn {
    display: inline-flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: var(--spacing-md) var(--spacing-lg);
    border: none;
    border-radius: var(--radius-md);
    font-size: var(--font-size-base);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    box-shadow: var(--shadow-md);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}
```

#### Animation System

```css
/* Loading animations */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

@keyframes shimmer {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

@keyframes ripple-animation {
    to {
        transform: scale(4);
        opacity: 0;
    }
}

/* Progress bar animations */
.progress-fill {
    position: relative;
    transition: width 0.5s ease;
}

.progress-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    animation: shimmer 2s infinite;
}
```

---

## 🔧 Configuration & Deployment

### Environment Configuration

#### Development Environment

```python
# dev_config.py
import os

class DevelopmentConfig:
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    EEL_PORT = 8000
    EEL_HOST = 'localhost'
    AUTO_RELOAD = True
    
    # File scanning settings
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB in dev
    SCAN_INTERVAL = 30  # 30 seconds in dev
    
    # Safety settings
    DRY_RUN_MODE = True
    CONFIRM_OPERATIONS = True
```

#### Production Environment

```python
# prod_config.py
class ProductionConfig:
    DEBUG = False
    LOG_LEVEL = 'INFO'
    EEL_PORT = 0  # Random available port
    EEL_HOST = '127.0.0.1'
    AUTO_RELOAD = False
    
    # File scanning settings
    MAX_FILE_SIZE = 1000 * 1024 * 1024  # 1GB in production
    SCAN_INTERVAL = 300  # 5 minutes in production
    
    # Safety settings
    DRY_RUN_MODE = False
    CONFIRM_OPERATIONS = True
```

### Build & Distribution

#### Creating Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed --name "FileOrganizerBot" main_eel.py

# Include web assets
pyinstaller --onefile --windowed --add-data "web;web" main_eel.py

# Advanced options
pyinstaller --onefile \
    --windowed \
    --name "FileOrganizerBot" \
    --icon "assets/icon.ico" \
    --add-data "web;web" \
    --add-data "config;config" \
    --hidden-import "watchdog.observers" \
    main_eel.py
```

#### Distribution Package Structure

```
FileOrganizerBot-v1.0.0/
├── FileOrganizerBot.exe       # Main executable
├── web/                       # Web assets
├── config/                    # Default configurations
├── docs/                      # Documentation
├── README.md                  # User guide
├── LICENSE                    # License file
└── installer/                 # Installation scripts
    ├── install.bat           # Windows installer
    ├── install.sh            # Unix installer
    └── uninstall.bat         # Windows uninstaller
```

### Docker Deployment

#### Dockerfile

```dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 organizer
USER organizer

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000 || exit 1

# Start application
CMD ["python", "main_eel.py"]
```

#### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  file-organizer:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
      - ./config:/app/config
      - ./logs:/app/logs
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
    restart: unless-stopped
    
  # Optional: Add monitoring
  monitoring:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
```

---

## 🔄 Contributing Guidelines

### Development Workflow

#### Git Workflow

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/file-organizer-bot.git
cd file-organizer-bot

# 2. Create feature branch
git checkout -b feature/new-feature-name

# 3. Make changes and commit
git add .
git commit -m "feat: add new feature description"

# 4. Push and create PR
git push origin feature/new-feature-name
```

#### Commit Message Convention

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance tasks

**Examples:**
```
feat(scanner): add duplicate detection algorithm
fix(ui): resolve modal close button issue
docs(readme): update installation instructions
style(css): improve button hover animations
refactor(config): simplify settings management
test(scanner): add unit tests for file filtering
chore(deps): update dependencies to latest versions
```

### Code Standards

#### Python Style Guide

```python
# Follow PEP 8 with these specifics:

# Imports
from pathlib import Path
from typing import Dict, List, Optional
import logging

# Class definitions
class FileScanner:
    """File scanning and analysis system.
    
    This class handles discovery, analysis, and categorization
    of files for organization purposes.
    """
    
    def __init__(self) -> None:
        self.scanned_files: List[Dict] = []
        self.logger = logging.getLogger(__name__)
    
    def scan_directories(self, directories: List[Path]) -> Dict:
        """Scan directories for files to organize.
        
        Args:
            directories: List of directory paths to scan
            
        Returns:
            Dictionary containing scan statistics and results
            
        Raises:
            PermissionError: If directory access is denied
            FileNotFoundError: If directory doesn't exist
        """
        pass

# Constants
MAX_FILE_SIZE_MB = 1000
DEFAULT_SCAN_INTERVAL = 300
SUPPORTED_EXTENSIONS = {'.pdf', '.doc', '.docx'}

# Type hints
def process_file(file_path: Path) -> Optional[Dict]:
    """Process a single file and return metadata."""
    pass
```

#### JavaScript Style Guide

```javascript
// Use modern ES6+ features

// Class definitions
class FileOrganizerApp {
    constructor() {
        this.state = {
            isScanning: false,
            totalFiles: 0,
            organizedFiles: 0
        };
        
        this.init();
    }
    
    /**
     * Initialize the application
     * Sets up event listeners and loads initial data
     */
    async init() {
        try {
            await this.loadConfiguration();
            this.bindEvents();
            this.startStatusPolling();
        } catch (error) {
            console.error('Failed to initialize app:', error);
        }
    }
    
    /**
     * Organize files based on current rules
     * @returns {Promise<Object>} Organization results
     */
    async organizeFiles() {
        if (this.state.isScanning) {
            throw new Error('Cannot organize while scanning');
        }
        
        this.state.isScanning = true;
        
        try {
            const result = await eel.organize_files()();
            this.updateStats(result);
            return result;
        } finally {
            this.state.isScanning = false;
        }
    }
}

// Constants
const CONFIG = {
    POLL_INTERVAL: 5000,
    MAX_LOG_ENTRIES: 100,
    ANIMATION_DURATION: 300
};

// Utility functions
const formatFileSize = (bytes) => {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;
    
    while (size >= 1024 && unitIndex < units.length - 1) {
        size /= 1024;
        unitIndex++;
    }
    
    return `${size.toFixed(1)} ${units[unitIndex]}`;
};
```

#### CSS Naming Convention

```css
/* BEM methodology */

/* Block */
.card { }

/* Element */
.card__header { }
.card__content { }
.card__footer { }

/* Modifier */
.card--large { }
.card--highlighted { }
.card__header--centered { }

/* State */
.card.is-loading { }
.card.is-active { }
.card.is-disabled { }

/* Utility classes */
.u-margin-bottom-lg { }
.u-text-center { }
.u-hidden { }
```

### Testing Requirements

#### Test Coverage

- **Minimum 80% code coverage** for new features
- **Unit tests** for all core functionality
- **Integration tests** for critical workflows
- **E2E tests** for user-facing features

#### Test Categories

```python
# Unit tests - Fast, isolated
def test_file_hash_calculation():
    """Test MD5 hash calculation accuracy."""
    pass

# Integration tests - Multiple components
def test_scan_and_organize_workflow():
    """Test complete scan-to-organize workflow."""
    pass

# Performance tests - Speed and memory
def test_large_directory_scan_performance():
    """Test scanning performance with 10k+ files."""
    pass

# Security tests - Safety and permissions
def test_system_file_exclusion():
    """Test that system files are never touched."""
    pass
```

### Documentation Requirements

#### Code Documentation

```python
def organize_files(directories: List[Path], 
                  rules: Dict, 
                  dry_run: bool = False) -> Dict:
    """Organize files according to specified rules.
    
    This function scans the provided directories and organizes files
    based on the given rules. It can run in dry-run mode for testing.
    
    Args:
        directories: List of directory paths to scan
        rules: Dictionary containing organization rules
        dry_run: If True, only simulate organization without moving files
        
    Returns:
        Dictionary containing:
            - files_moved: Number of files organized
            - files_skipped: Number of files skipped
            - errors: List of any errors encountered
            - space_saved: Bytes of space saved from duplicate handling
            
    Raises:
        ValueError: If directories list is empty
        PermissionError: If insufficient permissions for file operations
        
    Example:
        >>> rules = {"Documents": {"extensions": [".pdf"]}}
        >>> result = organize_files([Path("/Downloads")], rules, dry_run=True)
        >>> print(f"Would move {result['files_moved']} files")
    """
    pass
```

#### API Documentation

Use OpenAPI/Swagger format for API endpoints:

```yaml
# api-docs.yaml
openapi: 3.0.0
info:
  title: File Organizer Bot API
  version: 1.0.0
  description: Internal API for file organization operations

paths:
  /api/organize:
    post:
      summary: Organize files
      description: Organize files based on current rules and settings
      responses:
        '200':
          description: Organization completed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  files_moved:
                    type: integer
                    description: Number of files organized
                  space_saved:
                    type: integer
                    description: Bytes of space saved
```

---

## 🐛 Debugging & Troubleshooting

### Development Debugging

#### Python Debugging

```python
# Debug logging
import logging

# Enable debug mode
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Debug specific components
logger.debug(f"Scanning directory: {directory}")
logger.debug(f"Found {len(files)} files")
logger.debug(f"Organization plan: {plan}")

# Performance debugging
import time
import cProfile

def profile_function():
    start_time = time.time()
    # ... function code ...
    end_time = time.time()
    logger.info(f"Function took {end_time - start_time:.2f} seconds")

# Memory debugging
import tracemalloc

tracemalloc.start()
# ... code to profile ...
current, peak = tracemalloc.get_traced_memory()
print(f"Current memory usage: {current / 1024 / 1024:.1f} MB")
print(f"Peak memory usage: {peak / 1024 / 1024:.1f} MB")
tracemalloc.stop()
```

#### Frontend Debugging

```javascript
// Enable verbose logging
const DEBUG = true;

const logger = {
    debug: (...args) => DEBUG && console.log('[DEBUG]', ...args),
    info: (...args) => console.log('[INFO]', ...args),
    warn: (...args) => console.warn('[WARN]', ...args),
    error: (...args) => console.error('[ERROR]', ...args)
};

// Debug Eel communication
eel.set_host('ws://localhost:8000');

// Monitor all Eel calls
const originalEel = window.eel;
window.eel = new Proxy(originalEel, {
    get(target, prop) {
        if (typeof target[prop] === 'function') {
            return (...args) => {
                logger.debug(`Calling eel.${prop}`, args);
                const result = target[prop](...args);
                if (result instanceof Promise) {
                    return result.then(res => {
                        logger.debug(`eel.${prop} result:`, res);
                        return res;
                    });
                }
                return result;
            };
        }
        return target[prop];
    }
});
```

### Common Issues & Solutions

#### Performance Issues

**Issue**: Slow file scanning
```python
# Solution: Implement caching and batch processing
class OptimizedFileScanner:
    def __init__(self):
        self.file_cache = {}
        self.batch_size = 100
    
    def scan_with_cache(self, directory):
        cache_key = f"{directory}:{directory.stat().st_mtime}"
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        # Batch process files
        files = list(directory.iterdir())
        for i in range(0, len(files), self.batch_size):
            batch = files[i:i + self.batch_size]
            self.process_batch(batch)
```

**Issue**: Memory usage with large directories
```python
# Solution: Use generators and streaming
def scan_large_directory(directory):
    """Scan directory using generator to reduce memory usage."""
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            yield process_file(file_path)
            # Process one file at a time instead of loading all into memory
```

#### UI Responsiveness

**Issue**: UI freezing during operations
```javascript
// Solution: Use Web Workers for heavy operations
class WorkerManager {
    async organizeFiles() {
        return new Promise((resolve, reject) => {
            const worker = new Worker('js/organizer-worker.js');
            
            worker.postMessage({ command: 'organize' });
            
            worker.onmessage = (event) => {
                const { type, data } = event.data;
                
                if (type === 'progress') {
                    this.updateProgress(data.progress);
                } else if (type === 'complete') {
                    worker.terminate();
                    resolve(data);
                } else if (type === 'error') {
                    worker.terminate();
                    reject(new Error(data.message));
                }
            };
        });
    }
}
```

#### Cross-platform Issues

**Issue**: Path handling differences
```python
# Solution: Always use pathlib
from pathlib import Path
import os

def normalize_path(path_str):
    """Normalize path for cross-platform compatibility."""
    path = Path(path_str)
    
    # Handle Windows drive letters
    if os.name == 'nt' and len(str(path)) > 1 and str(path)[1] == ':':
        return path.resolve()
    
    # Handle Unix-style paths
    return path.expanduser().resolve()
```

### Monitoring & Metrics

#### Application Metrics

```python
# metrics.py
import time
from collections import defaultdict, deque
from typing import Dict, List

class MetricsCollector:
    def __init__(self):
        self.counters = defaultdict(int)
        self.timers = defaultdict(list)
        self.gauges = {}
    
    def increment(self, metric: str, value: int = 1):
        """Increment a counter metric."""
        self.counters[metric] += value
    
    def time_operation(self, metric: str):
        """Context manager for timing operations."""
        return TimerContext(self, metric)
    
    def set_gauge(self, metric: str, value: float):
        """Set a gauge metric value."""
        self.gauges[metric] = value
    
    def get_metrics(self) -> Dict:
        """Get all current metrics."""
        return {
            'counters': dict(self.counters),
            'timers': {k: {
                'count': len(v),
                'avg': sum(v) / len(v) if v else 0,
                'min': min(v) if v else 0,
                'max': max(v) if v else 0
            } for k, v in self.timers.items()},
            'gauges': self.gauges.copy()
        }

class TimerContext:
    def __init__(self, collector: MetricsCollector, metric: str):
        self.collector = collector
        self.metric = metric
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start_time
        self.collector.timers[self.metric].append(duration)

# Usage
metrics = MetricsCollector()

def scan_directories():
    with metrics.time_operation('scan_duration'):
        # ... scanning logic ...
        metrics.increment('files_scanned', files_found)
        metrics.set_gauge('scan_progress', progress_percentage)
```

#### Health Checks

```python
# health.py
from typing import Dict, List
import psutil
import time

class HealthChecker:
    def __init__(self):
        self.checks = []
        self.last_check = 0
        self.check_interval = 30  # seconds
    
    def add_check(self, name: str, check_func):
        """Add a health check function."""
        self.checks.append((name, check_func))
    
    def run_checks(self) -> Dict:
        """Run all health checks."""
        now = time.time()
        if now - self.last_check < self.check_interval:
            return self.cached_results
        
        results = {}
        overall_healthy = True
        
        for name, check_func in self.checks:
            try:
                result = check_func()
                results[name] = {
                    'status': 'healthy' if result else 'unhealthy',
                    'timestamp': now
                }
                if not result:
                    overall_healthy = False
            except Exception as e:
                results[name] = {
                    'status': 'error',
                    'error': str(e),
                    'timestamp': now
                }
                overall_healthy = False
        
        results['overall'] = {
            'status': 'healthy' if overall_healthy else 'unhealthy',
            'timestamp': now
        }
        
        self.cached_results = results
        self.last_check = now
        return results

# Health check functions
def check_disk_space():
    """Check if sufficient disk space is available."""
    usage = psutil.disk_usage('/')
    free_percent = (usage.free / usage.total) * 100
    return free_percent > 10  # At least 10% free space

def check_memory_usage():
    """Check if memory usage is reasonable."""
    memory = psutil.virtual_memory()
    return memory.percent < 90  # Less than 90% memory usage

def check_file_permissions():
    """Check if we can access monitored directories."""
    from utils.config_manager import config_manager
    directories = config_manager.get_directories_to_monitor()
    
    for directory in directories:
        if not directory.exists():
            return False
        if not os.access(directory, os.R_OK | os.W_OK):
            return False
    
    return True

# Setup health checker
health_checker = HealthChecker()
health_checker.add_check('disk_space', check_disk_space)
health_checker.add_check('memory_usage', check_memory_usage)
health_checker.add_check('file_permissions', check_file_permissions)
```

---

## 🚀 Performance Optimization

### Backend Optimization

#### File I/O Optimization

```python
import asyncio
import aiofiles
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

class AsyncFileScanner:
    def __init__(self, max_workers=4):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def scan_directory_async(self, directory: Path):
        """Asynchronously scan directory for better performance."""
        loop = asyncio.get_event_loop()
        
        # Get file list in thread pool to avoid blocking
        files = await loop.run_in_executor(
            self.executor, 
            lambda: list(directory.rglob('*'))
        )
        
        # Process files concurrently
        tasks = []
        for file_path in files:
            if file_path.is_file():
                task = self.process_file_async(file_path)
                tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return [r for r in results if not isinstance(r, Exception)]
    
    async def process_file_async(self, file_path: Path):
        """Process file asynchronously."""
        loop = asyncio.get_event_loop()
        
        # Get file stats in thread pool
        stats = await loop.run_in_executor(
            self.executor,
            lambda: file_path.stat()
        )
        
        # Calculate hash for small files only
        if stats.st_size < 10 * 1024 * 1024:  # 10MB
            file_hash = await self.calculate_hash_async(file_path)
        else:
            file_hash = None
        
        return {
            'path': file_path,
            'size': stats.st_size,
            'modified': stats.st_mtime,
            'hash': file_hash
        }
    
    async def calculate_hash_async(self, file_path: Path):
        """Calculate file hash asynchronously."""
        import hashlib
        
        hash_md5 = hashlib.md5()
        
        async with aiofiles.open(file_path, 'rb') as f:
            while chunk := await f.read(8192):
                hash_md5.update(chunk)
        
        return hash_md5.hexdigest()
```

#### Memory Management

```python
import gc
import weakref
from typing import Iterator

class MemoryEfficientScanner:
    def __init__(self):
        self.file_cache = weakref.WeakValueDictionary()
    
    def scan_with_memory_management(self, directory: Path) -> Iterator[Dict]:
        """Scan files with automatic memory management."""
        processed_count = 0
        
        for file_path in directory.rglob('*'):
            if file_path.is_file():
                file_info = self.process_file(file_path)
                yield file_info
                
                processed_count += 1
                
                # Force garbage collection every 1000 files
                if processed_count % 1000 == 0:
                    gc.collect()
    
    def get_file_info_cached(self, file_path: Path) -> Dict:
        """Get file info with caching based on modification time."""
        stat_info = file_path.stat()
        cache_key = f"{file_path}:{stat_info.st_mtime}"
        
        if cache_key in self.file_cache:
            return self.file_cache[cache_key]
        
        file_info = self.process_file(file_path)
        self.file_cache[cache_key] = file_info
        return file_info
```

### Frontend Optimization

#### Virtual Scrolling for Large Lists

```javascript
class VirtualScrollList {
    constructor(container, itemHeight, renderItem) {
        this.container = container;
        this.itemHeight = itemHeight;
        this.renderItem = renderItem;
        this.items = [];
        this.visibleItems = new Map();
        
        this.init();
    }
    
    init() {
        this.container.addEventListener('scroll', () => this.handleScroll());
        this.updateVisibleItems();
    }
    
    setItems(items) {
        this.items = items;
        this.container.style.height = `${items.length * this.itemHeight}px`;
        this.updateVisibleItems();
    }
    
    handleScroll() {
        requestAnimationFrame(() => this.updateVisibleItems());
    }
    
    updateVisibleItems() {
        const scrollTop = this.container.scrollTop;
        const containerHeight = this.container.clientHeight;
        
        const startIndex = Math.floor(scrollTop / this.itemHeight);
        const endIndex = Math.min(
            startIndex + Math.ceil(containerHeight / this.itemHeight) + 1,
            this.items.length
        );
        
        // Remove items that are no longer visible
        for (const [index, element] of this.visibleItems) {
            if (index < startIndex || index >= endIndex) {
                element.remove();
                this.visibleItems.delete(index);
            }
        }
        
        // Add new visible items
        for (let i = startIndex; i < endIndex; i++) {
            if (!this.visibleItems.has(i)) {
                const element = this.renderItem(this.items[i], i);
                element.style.position = 'absolute';
                element.style.top = `${i * this.itemHeight}px# File Organizer Bot - Developer Guide

![Developer Guide](assets/dev-banner.png)

**Complete technical documentation for developers contributing to or extending File Organizer Bot.**

---

## 🏗️ Architecture Overview

File Organizer Bot is built with a modern, modular architecture using Python backend and web frontend technologies.

### 🎯 Design Principles

- **Separation of Concerns**: Clear boundaries between modules
- **Cross-platform Compatibility**: Works on Windows, macOS, Linux
- **Modern UI/UX**: Web-based interface using modern standards
- **Extensibility**: Plugin-friendly architecture
- **Performance**: Efficient file operations and minimal resource usage
- **Safety First**: Multiple layers of data protection

### 📊 Technology Stack

#### Backend
- **Python 3.9+**: Core application logic
- **Eel**: Python-to-web bridge for UI communication
- **Watchdog**: Cross-platform file system monitoring
- **Pathlib**: Modern path handling
- **ConfigParser**: Configuration management
- **Threading**: Background processing

#### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with custom properties
- **Vanilla JavaScript**: No framework dependencies
- **Font Awesome**: Icon system
- **Web APIs**: File system access, local storage alternatives

#### Development Tools
- **Git**: Version control
- **Python Virtual Environments**: Dependency isolation
- **Black**: Code formatting
- **Pytest**: Testing framework

---

## 📁 Project Structure

```
file_organizer_bot/
├── main_eel.py                 # Main application entry point
├── config/
│   ├── settings.ini            # User configuration
│   └── rules.json             # Organization rules
├── core/
│   ├── __init__.py
│   ├── file_scanner.py        # File discovery and analysis
│   └── organizer.py           # File organization logic
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging system
│   └── config_manager.py      # Configuration handling
├── web/                       # Frontend assets
│   ├── index.html            # Main UI
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   └── app.js            # Frontend logic
│   └── assets/
│       └── icons/            # UI icons
├── logs/
│   └── organizer.log         # Application logs
├── tests/                     # Test suite
│   ├── test_scanner.py
│   ├── test_config.py
│   └── test_organizer.py
├── docs/                      # Documentation
│   ├── api.md
│   └── deployment.md
├── requirements.txt           # Python dependencies
├── README-USER.md            # User documentation
├── README-DEVELOPER.md       # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

---

## 🚀 Development Setup

### Prerequisites

- **Python 3.9+** (3.11+ recommended)
- **Git** for version control
- **Code Editor** (VS Code, PyCharm, etc.)
- **Modern Browser** (Chrome, Firefox, Safari, Edge)

### Local Development

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Development Dependencies**
   ```bash
   pip install pytest black flake8 mypy
   ```

5. **Run in Development Mode**
   ```bash
   python main_eel.py
   ```

### Development vs Production

#### Development Mode
- **Hot Reload**: Eel supports automatic reloading
- **Debug Logging**: Verbose output for troubleshooting
- **Dev Tools**: Browser developer tools accessible
- **Error Handling**: Detailed error messages

#### Production Mode
- **Optimized Assets**: Minified CSS/JS (future enhancement)
- **Error Handling**: User-friendly error messages
- **Performance**: Optimized for speed and resource usage
- **Logging**: Production-level logging

---

## 🧩 Core Components

### 1. File Scanner (`core/file_scanner.py`)

**Purpose**: Discovers, analyzes, and categorizes files for organization.

#### Key Classes

```python
class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}
        self.stats = {...}
    
    def scan_directories(self) -> Dict
    def _detect_duplicates(self)
    def create_organization_plan(self) -> Dict
    def execute_organization_plan(self, dry_run: bool = False) -> Dict
```

#### Core Methods

**`scan_directories()`**
- Recursively scans monitored directories
- Filters files based on safety rules
- Calculates file hashes for duplicate detection
- Returns comprehensive statistics

**`_detect_duplicates()`**
- Groups files by MD5 hash
- Implements intelligent "best file" selection
- Calculates space savings potential
- Marks files for duplicate handling

**`create_organization_plan()`**
- Applies file type rules and name patterns
- Resolves destination paths
- Handles edge cases and conflicts
- Returns organized plan structure

**`execute_organization_plan()`**
- Performs actual file movements
- Creates destination directories
- Handles naming conflicts
- Provides detailed operation logging

#### Extension Points

```python
# Custom file analysis
def _analyze_file_content(self, file_path: Path) -> Dict:
    """Override to add custom file analysis"""
    pass

# Custom duplicate detection
def _is_duplicate(self, file1: Dict, file2: Dict) -> bool:
    """Override for custom duplicate logic"""
    pass
```

### 2. Configuration Manager (`utils/config_manager.py`)

**Purpose**: Handles all application configuration and user settings.

#### Key Features

- **INI Format**: Human-readable configuration files
- **JSON Rules**: Flexible organization rule storage
- **Auto-creation**: Generates defaults on first run
- **Validation**: Ensures configuration integrity
- **Cross-platform**: Handles path differences

#### Configuration Sections

```ini
[GENERAL]
auto_organize = True
check_interval_minutes = 5
run_on_startup = False

[DIRECTORIES]
downloads_folder = /Users/username/Downloads
desktop_folder = /Users/username/Desktop
documents_folder = /Users/username/Documents

[ORGANIZATION]
handle_duplicates = move_to_folder
max_file_size_mb = 1000
min_file_age_hours = 1

[SAFETY]
backup_before_move = True
exclude_system_files = True
confirm_large_operations = True
```

#### Rules Schema

```json
{
  "file_type_rules": {
    "Documents": {
      "extensions": [".pdf", ".doc", ".docx"],
      "destination": "Documents/Files"
    }
  },
  "name_pattern_rules": {
    "Screenshots": {
      "patterns": ["screenshot", "screen shot"],
      "destination": "Pictures/Screenshots"
    }
  },
  "special_folders": {
    "create_unsure_folder": true,
    "unsure_folder_name": "Needs_Review"
  }
}
```

### 3. Logger (`utils/logger.py`)

**Purpose**: Comprehensive logging system for debugging and audit trails.

#### Features

- **Dual Output**: Console and file logging
- **Structured Logging**: JSON-compatible log entries
- **File Operations**: Special logging for file movements
- **Session Tracking**: Startup/shutdown logging
- **Cross-platform**: UTF-8 encoding for international filenames

#### Usage Examples

```python
from utils.logger import bot_logger

# Basic logging
bot_logger.info("Starting file scan")
bot_logger.error("Failed to access directory")
bot_logger.warning("Large file skipped")

# File operation logging
bot_logger.log_file_operation("MOVE", source_path, destination_path)

# Session logging
bot_logger.log_startup()
bot_logger.log_shutdown()
```

### 4. Web Interface (`web/`)

**Purpose**: Modern, responsive web-based user interface.

#### Architecture

- **SPA Design**: Single-page application with dynamic updates
- **Component-based**: Modular JavaScript classes
- **State Management**: Centralized application state
- **Real-time Updates**: WebSocket-like communication via Eel

#### Key JavaScript Classes

```javascript
class FileOrganizerApp {
    constructor() {
        this.currentStats = {...}
        this.init()
    }
    
    // Core operations
    async organizeFiles()
    async scanDirectories()
    
    // Settings management
    async loadSettings()
    async saveSettings()
    
    // UI updates
    updateStatus()
    updateStats()
    addLogEntry(type, message)
}
```

#### CSS Architecture

- **CSS Custom Properties**: Consistent theming system
- **Responsive Design**: Mobile-first approach
- **Component Styling**: Modular CSS organization
- **Animation System**: Smooth transitions and effects

```css
:root {
    /* Color system */
    --primary-color: #667eea;
    --bg-primary: #0f0f23;
    
    /* Typography */
    --font-family: 'Segoe UI', sans-serif;
    
    /* Spacing */
    --spacing-md: 1rem;
}
```

---

## 🔌 API Reference

### Eel-exposed Functions

File Organizer Bot uses Eel to expose Python functions to the web frontend.

#### Core Operations

```python
@eel.expose
def organize_files() -> Dict:
    """
    Organize files based on current rules and settings.
    
    Returns:
        Dict containing operation results:
        - files_moved: int
        - duplicates_handled: int
        - space_saved: int (bytes)
        - error: str (if any)
    """

@eel.expose
def scan_directories() -> Dict:
    """
    Scan monitored directories without organizing.
    
    Returns:
        Dict containing scan results:
        - stats: Dict with file counts
        - summary: Dict with breakdown by type
    """
```

#### Configuration

```python
@eel.expose
def get_settings() -> Dict:
    """Get all current configuration settings."""

@eel.expose
def save_settings(settings: Dict) -> Dict:
    """
    Save configuration settings.
    
    Args:
        settings: Dict with configuration sections
        
    Returns:
        Dict with success status and any errors
    """

@eel.expose
def get_monitored_directories() -> List[Dict]:
    """
    Get list of monitored directories with metadata.
    
    Returns:
        List of directory objects with:
        - path: str
        - exists: bool
        - file_count: int
    """
```

#### Custom Rules

```python
@eel.expose
def save_custom_rule(category: str, rule: Dict) -> Dict:
    """
    Save a custom organization rule.
    
    Args:
        category: Rule category name
        rule: Dict with extensions and destination
        
    Returns:
        Dict with success status
    """

@eel.expose
def delete_custom_rule(category: str) -> Dict:
    """Delete a custom organization rule."""
```

### Frontend API

#### JavaScript to Python Communication

```javascript
// Call Python function from JavaScript
const result = await eel.organize_files()();

// Handle results
if (result.error) {
    console.error('Organization failed:', result.error);
} else {
    console.log(`Organized ${result.files_moved} files`);
}
```

#### State Management

```javascript
class FileOrganizerApp {
    // Update application state
    updateStats() {
        this.currentStats.totalFiles = newCount;
        this.renderStats();
    }
    
    // Add log entries
    addLogEntry(type, message) {
        const timestamp = new Date().toLocaleTimeString();
        const entry = { timestamp, type, message };
        this.logEntries.unshift(entry);
        this.renderLog();
    }
}
```

---

## 🧪 Testing

### Test Structure

```
tests/
├── unit/
│   ├── test_file_scanner.py
│   ├── test_config_manager.py
│   └── test_logger.py
├── integration/
│   ├── test_organization_flow.py
│   └── test_settings_management.py
├── fixtures/
│   ├── sample_files/
│   └── test_configs/
└── conftest.py
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=core --cov=utils

# Run specific test file
pytest tests/unit/test_file_scanner.py

# Run with verbose output
pytest -v

# Run integration tests only
pytest tests/integration/
```

### Test Examples

#### Unit Tests

```python
# test_file_scanner.py
import pytest
from core.file_scanner import FileScanner
from pathlib import Path

class TestFileScanner:
    def setup_method(self):
        self.scanner = FileScanner()
    
    def test_scan_empty_directory(self, tmp_path):
        """Test scanning an empty directory."""
        result = self.scanner._scan_directory(tmp_path)
        assert result['files_found'] == 0
    
    def test_duplicate_detection(self, sample_files):
        """Test duplicate file detection."""
        # Create test files with same content
        file1 = sample_files / "test1.txt"
        file2 = sample_files / "test2.txt"
        content = "identical content"
        
        file1.write_text(content)
        file2.write_text(content)
        
        self.scanner.scanned_files = [
            self.scanner._get_file_info(file1),
            self.scanner._get_file_info(file2)
        ]
        
        self.scanner._detect_duplicates()
        assert len(self.scanner.duplicates) == 1
```

#### Integration Tests

```python
# test_organization_flow.py
import pytest
from pathlib import Path
from main_eel import bot

class TestOrganizationFlow:
    def test_full_organization_cycle(self, tmp_path):
        """Test complete organization workflow."""
        # Setup test environment
        test_dir = tmp_path / "test_files"
        test_dir.mkdir()
        
        # Create test files
        (test_dir / "document.pdf").write_text("PDF content")
        (test_dir / "image.jpg").write_bytes(b"JPG content")
        
        # Configure scanner to use test directory
        # ... configuration setup ...
        
        # Run organization
        result = bot.organize_now()
        
        # Verify results
        assert result['files_moved'] == 2
        assert not (test_dir / "document.pdf").exists()
        assert (tmp_path / "Documents" / "Files" / "document.pdf").exists()
```

### Test Fixtures

```python
# conftest.py
import pytest
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def sample_files():
    """Create temporary directory with sample files."""
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create various file types
    (temp_dir / "document.pdf").write_text("PDF content")
    (temp_dir / "image.jpg").write_bytes(b"JPG data")
    (temp_dir / "archive.zip").write_bytes(b"ZIP data")
    
    yield temp_dir
    
    # Cleanup
    shutil.rmtree(temp_dir)

@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'GENERAL': {
            'auto_organize': 'True',
            'check_interval_minutes': '5'
        },
        'ORGANIZATION': {
            'max_file_size_mb': '1000'
        }
    }
```

---

## 🎨 Frontend Development

### Component Architecture

The frontend follows a component-based architecture using vanilla JavaScript.

#### Core Components

```javascript
// Main application class
class FileOrganizerApp {
    // Component lifecycle
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    // Event handling
    bindEvents() {
        document.getElementById('organize-btn')
            .addEventListener('click', () => this.organizeFiles());
    }
}

// Modal management
class ModalManager {
    show(modalId) {
        document.getElementById(modalId).classList.add('show');
    }
    
    hide(modalId) {
        document.getElementById(modalId).classList.remove('show');
    }
}

// Settings management
class SettingsManager {
    async load() {
        const settings =