#!/usr/bin/env python3
"""
File Organizer Bot - Modern Web-based Interface
Cross-platform file organization system with modern web UI
"""

import sys
import os
import signal
import threading
import time
import eel
from pathlib import Path
from tkinter import filedialog
import tkinter as tk

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import our modules
from utils.logger import bot_logger
from utils.config_manager import config_manager

class FileOrganizerBot:
    def __init__(self):
        self.running = False
        self.background_thread = None
        
    def start(self, web_mode=True):
        """Start the file organizer bot"""
        bot_logger.log_startup()
        self.running = True
        
        try:
            # Load configuration
            bot_logger.info("Loading configuration...")
            self._validate_config()
            
            # Start background monitoring if auto-organize is enabled
            if config_manager.is_auto_organize_enabled():
                bot_logger.info("Auto-organize enabled - starting background monitoring")
                self._start_background_service()
            else:
                bot_logger.info("Auto-organize disabled - running in manual mode")
            
            # Start web UI
            if web_mode:
                self._start_web_ui()
            else:
                self._run_console_mode()
                
        except KeyboardInterrupt:
            bot_logger.info("Received interrupt signal")
            self.stop()
        except Exception as e:
            bot_logger.error(f"Critical error during startup: {e}")
            self.stop()
    
    def _validate_config(self):
        """Validate configuration and directories"""
        directories = config_manager.get_directories_to_monitor()
        valid_dirs = []
        
        for directory in directories:
            if directory.exists():
                valid_dirs.append(directory)
                bot_logger.info(f"Monitoring directory: {directory}")
            else:
                bot_logger.warning(f"Directory not found: {directory}")
        
        if not valid_dirs:
            bot_logger.warning("No valid directories to monitor found")
            return False
        
        return True
    
    def _start_background_service(self):
        """Start the background monitoring service"""
        self.background_thread = threading.Thread(
            target=self._background_monitor,
            name="BackgroundMonitor",
            daemon=True
        )
        self.background_thread.start()
        bot_logger.info("Background monitoring service started")
    
    def _background_monitor(self):
        """Background monitoring loop"""
        check_interval = config_manager.get_check_interval() * 60  # Convert to seconds
        bot_logger.info(f"Background monitor checking every {check_interval/60} minutes")
        
        while self.running:
            try:
                # This is where we'll add file scanning logic later
                bot_logger.debug("Background monitor: Checking for files to organize...")
                
                # For now, just sleep and show we're alive
                time.sleep(check_interval)
                
            except Exception as e:
                bot_logger.error(f"Error in background monitor: {e}")
                time.sleep(30)  # Wait 30 seconds before trying again
    
    def _start_web_ui(self):
        """Start the modern web interface"""
        try:
            bot_logger.info("Starting modern web interface...")
            
            # Initialize Eel with the web folder
            eel.init('web')
            
            # Start the web app
            eel.start('index.html', 
                     size=(1200, 800),
                     port=0,  # Use random available port
                     close_callback=self._on_web_close)
            
        except Exception as e:
            bot_logger.error(f"Error starting web interface: {e}")
            bot_logger.info("Falling back to console mode...")
            self._run_console_mode()
    
    def _run_console_mode(self):
        """Run in console mode without GUI"""
        bot_logger.info("Running in console mode")
        bot_logger.info("File Organizer Bot is running...")
        bot_logger.info("Press Ctrl+C to stop")
        
        try:
            # Keep the main thread alive
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            bot_logger.info("Console mode interrupted by user")
    
    def _on_web_close(self, page, sockets):
        """Handle web UI close"""
        bot_logger.info("Web interface closed")
        self.stop()
    
    def stop(self):
        """Stop the file organizer bot"""
        bot_logger.info("Stopping File Organizer Bot...")
        self.running = False
        
        # Wait for background thread to finish
        if self.background_thread and self.background_thread.is_alive():
            bot_logger.info("Waiting for background thread to stop...")
            self.background_thread.join(timeout=5)
        
        bot_logger.log_shutdown()

# Create global bot instance
bot = FileOrganizerBot()

# Eel exposed functions for web interface
@eel.expose
def organize_files():
    """Organize files (called from web interface)"""
    try:
        from core.file_scanner import file_scanner
        
        # Scan directories
        scan_stats = file_scanner.scan_directories()
        bot_logger.info(f"Scan found {scan_stats['files_found']} files, {scan_stats['duplicates_found']} duplicates")
        
        if scan_stats['files_found'] == 0:
            return {'files_moved': 0, 'message': 'No files found to organize'}
        
        # Handle duplicates first if any found
        duplicate_stats = {'duplicates_handled': 0, 'space_saved': 0}
        if scan_stats['duplicates_found'] > 0:
            duplicate_action = config_manager.get_setting('ORGANIZATION', 'handle_duplicates', 'move_to_folder')
            duplicate_stats = file_scanner.handle_duplicates(duplicate_action)
            bot_logger.info(f"Handled {duplicate_stats['duplicates_handled']} duplicates")
        
        # Create organization plan
        organization_plan = file_scanner.create_organization_plan()
        
        if not organization_plan:
            return {**scan_stats, **duplicate_stats, 'message': 'No files need organizing'}
        
        # Execute the plan
        execution_stats = file_scanner.execute_organization_plan(dry_run=False)
        
        # Combine stats
        combined_stats = {**scan_stats, **execution_stats, **duplicate_stats}
        bot_logger.info(f"Organization complete: {execution_stats['files_moved']} files organized")
        
        return combined_stats
        
    except Exception as e:
        bot_logger.error(f"Error during organization: {e}")
        return {'error': str(e)}

@eel.expose
def scan_directories():
    """Scan directories and return summary"""
    try:
        from core.file_scanner import file_scanner
        
        # Scan directories
        scan_stats = file_scanner.scan_directories()
        
        # Create plan to see what would happen
        file_scanner.create_organization_plan()
        summary = file_scanner.get_scan_summary()
        
        # Get duplicate summary if duplicates found
        duplicate_summary = None
        if scan_stats.get('duplicates_found', 0) > 0:
            duplicate_summary = file_scanner.get_duplicate_summary()
        
        result = {
            'stats': scan_stats,
            'summary': {**summary, 'duplicate_summary': duplicate_summary}
        }
        
        bot_logger.info(f"Scan complete: {scan_stats['files_found']} files found")
        return result
        
    except Exception as e:
        bot_logger.error(f"Error during scan: {e}")
        return {'error': str(e)}

@eel.expose
def get_status():
    """Get current bot status"""
    return {
        'running': bot.running,
        'auto_organize': config_manager.is_auto_organize_enabled(),
        'monitored_directories': len(config_manager.get_directories_to_monitor()),
        'background_active': bot.background_thread and bot.background_thread.is_alive()
    }

@eel.expose
def get_monitored_directories():
    """Get list of monitored directories with details"""
    directories = config_manager.get_directories_to_monitor()
    result = []
    
    for directory in directories:
        try:
            file_count = 0
            if directory.exists():
                files = list(directory.glob("*"))
                file_count = len([f for f in files if f.is_file()])
            
            result.append({
                'path': str(directory),
                'exists': directory.exists(),
                'file_count': file_count
            })
        except Exception as e:
            result.append({
                'path': str(directory),
                'exists': False,
                'file_count': 0,
                'error': str(e)
            })
    
    return result

@eel.expose
def set_auto_organize(enabled):
    """Toggle auto-organize setting"""
    try:
        config_manager.set_setting('GENERAL', 'auto_organize', str(enabled))
        bot_logger.info(f"Auto-organize {'enabled' if enabled else 'disabled'} by user")
        
        # Start or stop background service based on setting
        if enabled and not (bot.background_thread and bot.background_thread.is_alive()):
            bot._start_background_service()
        
        return True
    except Exception as e:
        bot_logger.error(f"Error setting auto-organize: {e}")
        return False

@eel.expose
def select_directory():
    """Open directory selection dialog"""
    try:
        # Create a temporary Tkinter root for the dialog
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        directory = filedialog.askdirectory(title="Select directory to monitor")
        root.destroy()
        
        if directory:
            # Add directory to config (simplified for now)
            bot_logger.info(f"User selected directory: {directory}")
            return directory
        
        return None
        
    except Exception as e:
        bot_logger.error(f"Error selecting directory: {e}")
        return None

@eel.expose
def get_settings():
    """Get all current settings"""
    try:
        return {
            'general': dict(config_manager.settings['GENERAL']) if config_manager.settings.has_section('GENERAL') else {},
            'organization': dict(config_manager.settings['ORGANIZATION']) if config_manager.settings.has_section('ORGANIZATION') else {},
            'safety': dict(config_manager.settings['SAFETY']) if config_manager.settings.has_section('SAFETY') else {},
            'directories': dict(config_manager.settings['DIRECTORIES']) if config_manager.settings.has_section('DIRECTORIES') else {},
            'rules': config_manager.rules
        }
    except Exception as e:
        bot_logger.error(f"Error getting settings: {e}")
        return {}

@eel.expose
def save_settings(settings):
    """Save settings to configuration"""
    try:
        # Update general settings
        if 'general' in settings:
            for key, value in settings['general'].items():
                config_manager.set_setting('GENERAL', key, str(value))
        
        # Update organization settings
        if 'organization' in settings:
            for key, value in settings['organization'].items():
                config_manager.set_setting('ORGANIZATION', key, str(value))
        
        # Update safety settings
        if 'safety' in settings:
            for key, value in settings['safety'].items():
                config_manager.set_setting('SAFETY', key, str(value))
        
        bot_logger.info("Settings saved successfully")
        return {'success': True}
        
    except Exception as e:
        bot_logger.error(f"Error saving settings: {e}")
        return {'success': False, 'error': str(e)}

@eel.expose
def reset_settings():
    """Reset all settings to defaults"""
    try:
        # Delete the settings file to force recreation with defaults
        if config_manager.settings_file.exists():
            config_manager.settings_file.unlink()
        
        # Recreate default settings
        config_manager._create_default_settings()
        
        # Also reset rules
        if config_manager.rules_file.exists():
            config_manager.rules_file.unlink()
        config_manager._create_default_rules()
        
        bot_logger.info("Settings reset to defaults")
        return {'success': True}
        
    except Exception as e:
        bot_logger.error(f"Error resetting settings: {e}")
        return {'success': False, 'error': str(e)}

@eel.expose
def save_custom_rule(category, rule):
    """Save a custom organization rule"""
    try:
        if 'file_type_rules' not in config_manager.rules:
            config_manager.rules['file_type_rules'] = {}
        
        config_manager.rules['file_type_rules'][category] = rule
        config_manager._save_rules()
        
        bot_logger.info(f"Custom rule '{category}' saved")
        return {'success': True}
        
    except Exception as e:
        bot_logger.error(f"Error saving custom rule: {e}")
        return {'success': False, 'error': str(e)}

@eel.expose
def delete_custom_rule(category):
    """Delete a custom organization rule"""
    try:
        if 'file_type_rules' in config_manager.rules and category in config_manager.rules['file_type_rules']:
            del config_manager.rules['file_type_rules'][category]
            config_manager._save_rules()
            
            bot_logger.info(f"Custom rule '{category}' deleted")
            return {'success': True}
        else:
            return {'success': False, 'error': 'Rule not found'}
        
    except Exception as e:
        bot_logger.error(f"Error deleting custom rule: {e}")
        return {'success': False, 'error': str(e)}

def setup_signal_handlers(bot):
    """Setup signal handlers for graceful shutdown"""
    def signal_handler(signum, frame):
        bot_logger.info(f"Received signal {signum}")
        bot.stop()
        sys.exit(0)
    
    # Handle Ctrl+C and termination signals
    signal.signal(signal.SIGINT, signal_handler)
    if hasattr(signal, 'SIGTERM'):
        signal.signal(signal.SIGTERM, signal_handler)

def main():
    """Main function"""
    # Parse command line arguments
    web_mode = True  # Default to web UI mode
    
    if len(sys.argv) > 1:
        if '--console' in sys.argv or '--no-web' in sys.argv:
            web_mode = False
            print("Console mode requested via command line")
        elif '--web' in sys.argv:
            web_mode = True
            print("Web UI mode requested via command line")
    
    print(f"Starting in {'Web UI' if web_mode else 'Console'} mode...")
    
    # Setup signal handlers for graceful shutdown
    setup_signal_handlers(bot)
    
    # Start the bot
    try:
        bot.start(web_mode=web_mode)
    except Exception as e:
        bot_logger.error(f"Fatal error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()