import logging
import os
from pathlib import Path
from datetime import datetime

class BotLogger:
    def __init__(self, log_level=logging.INFO):
        self.log_level = log_level
        self.logger = None
        self._setup_logger()
    
    def _setup_logger(self):
        """Set up the logger with file and console handlers"""
        # Create logger
        self.logger = logging.getLogger('FileOrganizerBot')
        self.logger.setLevel(self.log_level)
        
        # Prevent duplicate handlers
        if self.logger.handlers:
            self.logger.handlers.clear()
        
        # Create logs directory if it doesn't exist
        log_dir = Path('logs')
        log_dir.mkdir(exist_ok=True)
        
        # Create file handler with timestamp
        log_file = log_dir / 'organizer.log'
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        
        # Create console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Add formatter to handlers
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers to logger
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def info(self, message):
        """Log info message"""
        self.logger.info(message)
    
    def error(self, message):
        """Log error message"""
        self.logger.error(message)
    
    def warning(self, message):
        """Log warning message"""
        self.logger.warning(message)
    
    def debug(self, message):
        """Log debug message"""
        self.logger.debug(message)
    
    def log_file_operation(self, operation, source_path, destination_path=None):
        """Log file operations specifically"""
        if destination_path:
            self.info(f"FILE_OP: {operation} - {source_path} -> {destination_path}")
        else:
            self.info(f"FILE_OP: {operation} - {source_path}")
    
    def log_startup(self):
        """Log bot startup"""
        self.info("="*50)
        self.info("File Organizer Bot Starting Up")
        self.info(f"Startup Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.info("="*50)
    
    def log_shutdown(self):
        """Log bot shutdown"""
        self.info("="*50)
        self.info("File Organizer Bot Shutting Down")
        self.info(f"Shutdown Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.info("="*50)

# Global logger instance
bot_logger = BotLogger()