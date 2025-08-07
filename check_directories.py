from pathlib import Path
from utils.config_manager import config_manager

print("Checking configured directories...")
print()

# First, let's see what's actually in the config
print("=== CONFIGURATION DEBUG ===")
if config_manager.settings.has_section('DIRECTORIES'):
    print("DIRECTORIES section found:")
    for key, value in config_manager.settings['DIRECTORIES'].items():
        print(f"  {key} = {value}")
else:
    print("NO DIRECTORIES section found in config!")

print()

directories = config_manager.get_directories_to_monitor()
print(f"Found {len(directories)} configured directories:")

for i, directory in enumerate(directories, 1):
    exists = directory.exists()
    status = "✓ EXISTS" if exists else "✗ NOT FOUND"
    print(f"{i}. {directory} - {status}")
    
    if exists:
        try:
            files = list(directory.glob("*"))
            file_count = len([f for f in files if f.is_file()])
            print(f"   → Contains {file_count} files")
        except PermissionError:
            print("   → Permission denied")

print()
print("Your home directory:", Path.home())
print("Common directories to check:")
common_dirs = [
    Path.home() / "Downloads",
    Path.home() / "Desktop", 
    Path.home() / "Documents",
    Path.home() / "Pictures"
]

for directory in common_dirs:
    exists = directory.exists()
    status = "✓" if exists else "✗"
    file_count = 0
    if exists:
        try:
            files = list(directory.glob("*"))
            file_count = len([f for f in files if f.is_file()])
        except:
            pass
    print(f"{status} {directory} ({file_count} files)")