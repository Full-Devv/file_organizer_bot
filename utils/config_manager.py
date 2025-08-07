import configparser
import json
import os
from pathlib import Path
from utils.logger import bot_logger

class ConfigManager:
    def __init__(self):
        self.config_dir = Path('config')
        self.settings_file = self.config_dir / 'settings.ini'
        self.rules_file = self.config_dir / 'rules.json'
        
        # Ensure config directory exists
        self.config_dir.mkdir(exist_ok=True)
        
        # Initialize configuration
        self.settings = configparser.ConfigParser()
        self.rules = {}
        
        # Load or create default configurations
        self._load_settings()
        self._load_rules()
    
    def _load_settings(self):
        """Load settings from INI file or create default"""
        if self.settings_file.exists():
            try:
                self.settings.read(self.settings_file, encoding='utf-8')
                bot_logger.info("Settings loaded from config file")
            except Exception as e:
                bot_logger.error(f"Error loading settings: {e}")
                self._create_default_settings()
        else:
            self._create_default_settings()
    
    def _create_default_settings(self):
        """Create default settings configuration"""
        bot_logger.info("Creating default settings configuration")
        
        # General Settings
        self.settings['GENERAL'] = {
            'auto_organize': 'True',
            'run_on_startup': 'False',
            'check_interval_minutes': '5',
            'enable_undo': 'True',
            'max_undo_history': '50'
        }
        
        # Directories to Monitor
        home = Path.home()
        self.settings['DIRECTORIES'] = {
            'downloads_folder': str(home / 'Downloads'),
            'desktop_folder': str(home / 'Desktop'),
            'documents_folder': str(home / 'Documents'),
            'watch_subdirectories': 'True'
        }
        
        # Organization Settings
        self.settings['ORGANIZATION'] = {
            'create_date_folders': 'False',
            'handle_duplicates': 'move_to_folder',
            'min_file_age_hours': '1',
            'organize_hidden_files': 'False',
            'max_file_size_mb': '1000'
        }
        
        # Safety Settings
        self.settings['SAFETY'] = {
            'backup_before_move': 'True',
            'exclude_system_files': 'True',
            'exclude_program_files': 'True',
            'confirm_large_operations': 'True'
        }
        
        self._save_settings()
    
    def _save_settings(self):
        """Save settings to INI file"""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                self.settings.write(f)
            bot_logger.info("Settings saved successfully")
        except Exception as e:
            bot_logger.error(f"Error saving settings: {e}")
    
    def _load_rules(self):
        """Load organization rules from JSON file or create default"""
        if self.rules_file.exists():
            try:
                with open(self.rules_file, 'r', encoding='utf-8') as f:
                    self.rules = json.load(f)
                bot_logger.info("Organization rules loaded from config file")
            except Exception as e:
                bot_logger.error(f"Error loading rules: {e}")
                self._create_default_rules()
        else:
            self._create_default_rules()
    
    def _create_default_rules(self):
        """Create default organization rules"""
        bot_logger.info("Creating default organization rules")
        
        self.rules = {
            "file_type_rules": {
                "Documents": {
                    "extensions": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"],
                    "destination": "Documents/Files"
                },
                "Images": {
                    "extensions": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
                    "destination": "Pictures/Organized"
                },
                "Videos": {
                    "extensions": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv"],
                    "destination": "Videos/Organized"
                },
                "Audio": {
                    "extensions": [".mp3", ".wav", ".flac", ".aac", ".wma"],
                    "destination": "Music/Organized"
                },
                "Archives": {
                    "extensions": [".zip", ".rar", ".7z", ".tar", ".gz"],
                    "destination": "Documents/Archives"
                },
                "Executables": {
                    "extensions": [".exe", ".msi", ".deb", ".dmg", ".app"],
                    "destination": "Downloads/Software"
                },
                "Spreadsheets": {
                    "extensions": [".xls", ".xlsx", ".csv", ".ods"],
                    "destination": "Documents/Spreadsheets"
                },
                "Presentations": {
                    "extensions": [".ppt", ".pptx", ".odp"],
                    "destination": "Documents/Presentations"
                }
            },
            "name_pattern_rules": {
                "Screenshots": {
                    "patterns": ["screenshot", "screen shot", "capture"],
                    "destination": "Pictures/Screenshots"
                },
                "Downloads": {
                    "patterns": ["download", "temp", "tmp"],
                    "destination": "Downloads/Temp"
                }
            },
            "special_folders": {
                "create_unsure_folder": True,
                "unsure_folder_name": "Needs_Review",
                "create_duplicates_folder": True,
                "duplicates_folder_name": "Duplicates"
            }
        }
        
        self._save_rules()
    
    def _save_rules(self):
        """Save rules to JSON file"""
        try:
            with open(self.rules_file, 'w', encoding='utf-8') as f:
                json.dump(self.rules, f, indent=4, ensure_ascii=False)
            bot_logger.info("Organization rules saved successfully")
        except Exception as e:
            bot_logger.error(f"Error saving rules: {e}")
    
    # Getter methods for easy access
    def get_setting(self, section, key, fallback=None):
        """Get a setting value"""
        try:
            return self.settings.get(section, key, fallback=fallback)
        except:
            return fallback
    
    def get_bool_setting(self, section, key, fallback=False):
        """Get a boolean setting"""
        try:
            return self.settings.getboolean(section, key, fallback=fallback)
        except:
            return fallback
    
    def get_int_setting(self, section, key, fallback=0):
        """Get an integer setting"""
        try:
            return self.settings.getint(section, key, fallback=fallback)
        except:
            return fallback
    
    def set_setting(self, section, key, value):
        """Set a setting value"""
        if section not in self.settings:
            self.settings.add_section(section)
        self.settings.set(section, key, str(value))
        self._save_settings()
    
    def get_file_type_rules(self):
        """Get file type organization rules"""
        return self.rules.get('file_type_rules', {})
    
    def get_name_pattern_rules(self):
        """Get name pattern rules"""
        return self.rules.get('name_pattern_rules', {})
    
    def get_directories_to_monitor(self):
        """Get list of directories to monitor"""
        directories = []
        if self.settings.has_section('DIRECTORIES'):
            for key, value in self.settings['DIRECTORIES'].items():
                if key.endswith('_folder') and value:
                    path = Path(value)
                    if path.exists():  # Only add directories that actually exist
                        directories.append(path)
                    else:
                        bot_logger.warning(f"Configured directory does not exist: {path}")
        
        if not directories:
            bot_logger.warning("No valid directories found in configuration")
        else:
            bot_logger.info(f"Monitoring {len(directories)} directories")
            
        return directories
    
    def is_auto_organize_enabled(self):
        """Check if auto organization is enabled"""
        return self.get_bool_setting('GENERAL', 'auto_organize', True)
    
    def get_check_interval(self):
        """Get check interval in minutes"""
        return self.get_int_setting('GENERAL', 'check_interval_minutes', 5)

# Global config instance
config_manager = ConfigManager()