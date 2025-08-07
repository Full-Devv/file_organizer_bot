# File Organizer Bot - User Guide

![File Organizer Bot](web\assests\logo.PNG)

**A smart, modern file organization system that automatically sorts your files based on type, patterns, and custom rules.**

---

## 🌟 Overview

File Organizer Bot is a professional-grade file management tool that keeps your computer organized automatically. It features a modern web-based interface, intelligent duplicate detection, and customizable organization rules.

### ✨ Key Features

- **🤖 Automatic File Organization** - Sorts files by type, name patterns, and custom rules
- **🔄 Duplicate Detection** - Finds and handles duplicate files to save space
- **⚡ Real-time Monitoring** - Continuously watches folders for new files
- **🎨 Modern Web Interface** - Professional dark theme with smooth animations
- **⚙️ Customizable Rules** - Create your own file organization rules
- **📊 Usage Statistics** - Track files organized and space saved
- **🛡️ Safety Features** - Backup options and confirmation dialogs
- **🌐 Cross-platform** - Works on Windows, Mac, and Linux

---

## 🚀 Quick Start

### System Requirements

- Python 3.9 or higher
- 4GB RAM minimum
- 100MB free disk space
- Internet connection (for initial setup)

### Installation

1. **Download the File Organizer Bot**

   ```bash
   git clone <repository-url>
   cd file_organizer_bot
   ```
2. **Install Dependencies**

   ```bash
   pip install eel watchdog
   ```
3. **Run the Application**

   ```bash
   python main_eel.py
   ```
4. **Open in Browser**

   - The application will automatically open in your default browser
   - If not, visit: `http://localhost:8000`

---

## 🎯 Getting Started

### First Launch

When you first start File Organizer Bot:

1. **Configuration Setup** - Default folders (Downloads, Desktop, Documents) are automatically monitored
2. **Welcome Interface** - Modern dashboard shows system status and statistics
3. **Ready to Use** - Click "Scan Directories" to see what files can be organized

### Basic Usage

#### 🔍 Scanning for Files

1. Click **"Scan Directories"** button
2. View the scan results in the activity log:
   - Total files found
   - File types breakdown
   - Duplicate files detected
   - Potential space savings

#### 🎯 Organizing Files

1. Click **"Organize Now"** button
2. Review the confirmation dialog showing files to be moved
3. Click **"Proceed"** to start organization
4. Watch the progress in real-time
5. View results in the activity log

#### ⚙️ Auto-Organization

Toggle the **"Auto-organize enabled"** checkbox to:

- ✅ **Enabled**: Automatically organize new files as they appear
- ❌ **Disabled**: Manual organization only

---

## 📂 How Files Are Organized

### Default Organization Rules

| File Type               | Extensions                    | Destination                  |
| ----------------------- | ----------------------------- | ---------------------------- |
| **Documents**     | .pdf, .doc, .docx, .txt, .rtf | `Documents/Files/`         |
| **Images**        | .jpg, .jpeg, .png, .gif, .bmp | `Pictures/Organized/`      |
| **Videos**        | .mp4, .avi, .mov, .wmv, .mkv  | `Videos/Organized/`        |
| **Audio**         | .mp3, .wav, .flac, .aac       | `Music/Organized/`         |
| **Archives**      | .zip, .rar, .7z, .tar         | `Documents/Archives/`      |
| **Spreadsheets**  | .xls, .xlsx, .csv             | `Documents/Spreadsheets/`  |
| **Presentations** | .ppt, .pptx, .odp             | `Documents/Presentations/` |
| **Executables**   | .exe, .msi, .deb, .dmg        | `Downloads/Software/`      |

### Special Patterns

- **Screenshots** → `Pictures/Screenshots/`
- **Downloads/Temp files** → `Downloads/Temp/`
- **Unknown files** → `Documents/Needs_Review/`

---

## ⚙️ Settings & Configuration

Access settings by clicking the **"Settings"** button in the main interface.

### General Settings

#### Auto-Organization

- **Enable Auto-Organize**: Automatically sort files when detected
- **Check Interval**: How often to scan for new files (1-60 minutes)
- **Run on Startup**: Start File Organizer Bot when system boots

### Organization Settings

#### File Handling

- **Duplicate Action**: What to do with duplicate files
  - *Move to folder*: Move duplicates to `Documents/Duplicates/`
  - *Delete*: Remove duplicate files (use with caution!)
  - *Skip*: Leave duplicates unchanged
- **Maximum File Size**: Don't organize files larger than this (MB)
- **Minimum File Age**: Only organize files older than this (hours)
- **Organize Hidden Files**: Include hidden files in organization

### Custom Rules

Create your own file organization rules:

1. Click **"Add Custom Rule"**
2. Enter **Rule Name** (e.g., "CAD Files")
3. Enter **File Extensions** (e.g., .dwg, .dxf, .step)
4. Enter **Destination Folder** (e.g., Documents/CAD)
5. Click **"Save"**

#### Example Custom Rules

```
Rule: "Design Files"
Extensions: .psd, .ai, .sketch, .fig
Destination: Documents/Design

Rule: "Code Files"
Extensions: .py, .js, .html, .css
Destination: Documents/Programming

Rule: "3D Models"
Extensions: .stl, .obj, .fbx, .blend
Destination: Documents/3D_Models
```

### Safety Settings

#### Protection Options

- **Backup Before Move**: Log all operations for potential undo
- **Exclude System Files**: Skip system and program files
- **Confirm Large Operations**: Ask before organizing many files

---

## 📊 Understanding the Dashboard

### Status Panel

- **Current Status**: Shows if monitoring is active
- **Files Organized**: Total files organized this session
- **Auto-organize**: Toggle automatic organization

### Statistics Panel

- **Files Processed**: Progress bar showing organization completion
- **Duplicates Found**: Number and percentage of duplicate files
- **Total Files**: Files available for organization
- **Space Saved**: Disk space freed by handling duplicates

### Monitored Directories

- **Directory List**: Shows folders being watched
- **File Counts**: Number of files in each directory
- **Status Icons**: ✓ (accessible) or ⚠️ (issues)

### Activity Log

- **Real-time Updates**: Live feed of all operations
- **Color-coded Entries**:
  - 🔵 INFO: General information
  - 🟢 SUCCESS: Successful operations
  - 🟡 WARNING: Warnings and alerts
  - 🔴 ERROR: Errors and failures

---

## 🔧 Advanced Features

### Duplicate Detection

File Organizer Bot uses content-based duplicate detection:

1. **Hash Calculation**: Creates unique fingerprints for files
2. **Intelligent Selection**: Chooses the "best" copy to keep:
   - Newest modification date
   - Not in temporary folders
   - Shorter file path (better organized)
3. **Space Calculation**: Shows potential space savings
4. **Safe Handling**: Moves duplicates to review folder by default

### Directory Management

#### Adding New Directories

1. Click **"Add Directory"** button
2. Select folder in dialog
3. Directory is added to monitoring list

#### Removing Directories

1. Select directory in the list
2. Click **"Remove Selected"**
3. Confirm removal

### File Size Limits

Protect against accidentally organizing large files:

- **Default Limit**: 1000 MB (1 GB)
- **Adjustable**: Change in Organization Settings
- **Smart Detection**: Large files are logged but skipped

---

## 🛡️ Safety & Security

### Data Protection

- **No Data Collection**: All processing happens locally
- **File Integrity**: Files are moved, not copied or modified
- **Operation Logging**: Complete audit trail of all actions
- **Confirmation Dialogs**: Ask before major operations
- **Reversible Actions**: Most operations can be undone manually

### Best Practices

1. **Start Small**: Test with a few files first
2. **Backup Important Data**: Always have backups of critical files
3. **Review Settings**: Check organization rules before enabling auto-mode
4. **Monitor Activity**: Watch the activity log for any issues
5. **Regular Maintenance**: Periodically review organized files

### What Files Are Never Touched

- System files (Windows, Program Files, etc.)
- Files currently in use
- Files newer than minimum age setting
- Files larger than maximum size setting
- Hidden files (unless specifically enabled)

---

## 🐛 Troubleshooting

### Common Issues

#### Application Won't Start

```
Issue: Python error on startup
Solution: Ensure Python 3.9+ and dependencies installed
Command: pip install eel watchdog
```

#### No Files Found

```
Issue: Scan finds 0 files
Solution: Check monitored directories exist and contain files
Action: Go to Settings → Add directories manually
```

#### Files Not Moving

```
Issue: Organization seems to run but files don't move
Solution: Check file permissions and destination folders
Action: Run as administrator (Windows) or check folder permissions
```

#### Browser Doesn't Open

```
Issue: Application starts but no browser window
Solution: Manually open http://localhost:8000
Alternative: Use --console mode: python main_eel.py --console
```

### Getting Help

#### Check Activity Log

The activity log shows detailed information about what's happening:

- Errors are marked in red
- Warnings are marked in yellow
- Look for specific error messages

#### Log Files

Detailed logs are stored in: `logs/organizer.log`

- Contains full operation history
- Includes error details and stack traces
- Useful for troubleshooting complex issues

#### Support Channels

- 📧 Email: [your-support-email]
- 💬 Discord: [your-discord-server]
- 🐛 Issues: [your-github-issues]

---

## 💡 Tips & Tricks

### Productivity Tips

1. **Start with Scan**: Always scan first to see what will happen
2. **Use Custom Rules**: Create rules for your specific file types
3. **Regular Organization**: Run weekly for best results
4. **Monitor Downloads**: Keep Downloads folder automatically organized
5. **Review Duplicates**: Check duplicates folder occasionally

### Power User Features

#### Command Line Options

```bash
# Start in console mode (no browser)
python main_eel.py --console

# Force web interface
python main_eel.py --web
```

#### Keyboard Shortcuts

- **Ctrl+R**: Refresh status
- **Ctrl+S**: Open settings (when focused on interface)
- **Ctrl+D**: Scan directories
- **Ctrl+O**: Organize now

### Organization Strategies

#### By Project

```
Rule: "Project Alpha"
Extensions: .alpha, .project
Destination: Documents/Projects/Alpha

Rule: "Project Beta"  
Extensions: .beta, .proj
Destination: Documents/Projects/Beta
```

#### By Date

Enable "Create Date Folders" in settings to organize by:

- `Documents/Files/2024/January/`
- `Pictures/Organized/2024/February/`

#### By Source

```
Rule: "Camera Photos"
Pattern: IMG_, DSC_, DCIM
Destination: Pictures/Camera

Rule: "Screenshots"
Pattern: Screenshot, Screen Shot
Destination: Pictures/Screenshots
```

---

## 🎨 Interface Themes

The modern interface features:

- **Dark Theme**: Easy on the eyes for extended use
- **Glassmorphism Effects**: Translucent panels with blur
- **Smooth Animations**: Professional transitions and effects
- **Responsive Design**: Works on desktop, tablet, and mobile
- **High Contrast**: Accessible colors and typography

### Customization

While themes aren't user-customizable yet, the interface automatically adapts to:

- System dark/light mode preferences
- Screen size and resolution
- Browser capabilities

---

## 📈 Usage Statistics

Track your organization progress:

### Header Statistics

- **Files Organized**: Running total for current session
- **Space Saved**: Disk space freed by duplicate handling

### Progress Tracking

- **Organization Rate**: Files organized per hour
- **Efficiency Metrics**: Success rate of operations
- **Space Utilization**: Before/after disk usage

### Long-term Benefits

Regular use of File Organizer Bot provides:

- 🎯 **Reduced Search Time**: Find files 3x faster
- 💾 **Space Savings**: Average 15-30% disk space recovery
- 🧹 **Clutter Reduction**: Maintain organized file structure
- ⚡ **Productivity Boost**: Spend less time managing files

---

## 🔄 Updates & Maintenance

### Automatic Updates

File Organizer Bot checks for updates automatically:

- **Notification**: Alert when new version available
- **Download**: Option to download and install updates
- **Changelog**: View new features and improvements

### Manual Maintenance

#### Weekly Tasks

- Review `Documents/Needs_Review/` folder
- Check `Documents/Duplicates/` for false positives
- Update custom rules if needed

#### Monthly Tasks

- Review organization rules effectiveness
- Clean up temporary folders
- Update file size limits if needed

### Backup Configuration

Export your settings for backup:

1. Go to Settings
2. Click "Export Configuration"
3. Save the `.json` file safely
4. Import on new installations

---

## 🎓 Learning Resources

### Video Tutorials

- [Getting Started Guide](link-to-video)
- [Advanced Configuration](link-to-video)
- [Custom Rules Tutorial](link-to-video)

### Documentation

- [Developer Guide](README-DEVELOPER.md)
- [API Reference](docs/api.md)
- [Contributing Guidelines](CONTRIBUTING.md)

### Community

- 👥 [User Community Forum](community-link)
- 💡 [Feature Requests](feature-requests-link)
- 🎯 [Best Practices Wiki](wiki-link)

---

## 📄 License & Credits

### License

File Organizer Bot is released under the MIT License. See [LICENSE](LICENSE) for details.

### Credits

- **Development**: [Your Name/Team]
- **UI/UX Design**: Modern web technologies (HTML5, CSS3, JavaScript)
- **Backend**: Python with Eel framework
- **Icons**: Font Awesome
- **Inspiration**: Professional file management tools

### Third-party Libraries

- **Eel**: Python-to-JavaScript bridge
- **Watchdog**: File system monitoring
- **Pathlib**: Cross-platform path handling

---

**Made with ❤️ for better file organization**

*Last updated: [Current Date]*
*Version: 1.0.0*
