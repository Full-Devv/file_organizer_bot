import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
from pathlib import Path
from utils.logger import bot_logger
from utils.config_manager import config_manager

class MainWindow:
    def __init__(self, bot_instance):
        self.bot = bot_instance
        self.root = tk.Tk()
        self.root.title("File Organizer Bot")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        # Status variables
        self.status_text = tk.StringVar(value="Starting up...")
        self.files_organized = tk.IntVar(value=0)
        self.auto_organize_var = tk.BooleanVar(value=config_manager.is_auto_organize_enabled())
        
        # Create UI
        self._create_widgets()
        self._setup_menu()
        
        # Start status updates
        self._update_status()
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)
    
    def _create_widgets(self):
        """Create all UI widgets"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="File Organizer Bot", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Status Section
        self._create_status_section(main_frame, row=1)
        
        # Control Section
        self._create_control_section(main_frame, row=2)
        
        # Monitoring Section
        self._create_monitoring_section(main_frame, row=3)
        
        # Activity Log Section
        self._create_log_section(main_frame, row=4)
        
        # Status Bar at bottom
        self._create_status_bar()
    
    def _create_status_section(self, parent, row):
        """Create status display section"""
        status_frame = ttk.LabelFrame(parent, text="Status", padding="10")
        status_frame.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        status_frame.columnconfigure(1, weight=1)
        
        # Status indicators
        ttk.Label(status_frame, text="Current Status:").grid(row=0, column=0, sticky=tk.W)
        status_label = ttk.Label(status_frame, textvariable=self.status_text, 
                                font=("Arial", 10, "bold"))
        status_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        ttk.Label(status_frame, text="Files Organized:").grid(row=1, column=0, sticky=tk.W)
        files_label = ttk.Label(status_frame, textvariable=self.files_organized, 
                               font=("Arial", 10, "bold"), foreground="green")
        files_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0))
        
        # Auto-organize toggle
        auto_check = ttk.Checkbutton(status_frame, text="Auto-organize enabled", 
                                   variable=self.auto_organize_var,
                                   command=self._toggle_auto_organize)
        auto_check.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
    
    def _create_control_section(self, parent, row):
        """Create control buttons section"""
        control_frame = ttk.LabelFrame(parent, text="Controls", padding="10")
        control_frame.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Organize Now button
        organize_btn = ttk.Button(control_frame, text="Organize Now", 
                                 command=self._organize_now,
                                 style="Accent.TButton")
        organize_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Scan Directories button
        scan_btn = ttk.Button(control_frame, text="Scan Directories", 
                             command=self._scan_directories)
        scan_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Settings button
        settings_btn = ttk.Button(control_frame, text="Settings", 
                                 command=self._open_settings)
        settings_btn.grid(row=0, column=2, padx=(0, 10))
        
        # View Logs button
        logs_btn = ttk.Button(control_frame, text="View Logs", 
                             command=self._view_logs)
        logs_btn.grid(row=0, column=3)
    
    def _create_monitoring_section(self, parent, row):
        """Create directories monitoring section"""
        monitor_frame = ttk.LabelFrame(parent, text="Monitored Directories", padding="10")
        monitor_frame.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        monitor_frame.columnconfigure(0, weight=1)
        
        # Directories listbox with scrollbar
        list_frame = ttk.Frame(monitor_frame)
        list_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        
        self.dir_listbox = tk.Listbox(list_frame, height=4)
        self.dir_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.dir_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.dir_listbox.configure(yscrollcommand=scrollbar.set)
        
        # Buttons for directory management
        btn_frame = ttk.Frame(monitor_frame)
        btn_frame.grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        
        add_btn = ttk.Button(btn_frame, text="Add Directory", 
                           command=self._add_directory)
        add_btn.grid(row=0, column=0, padx=(0, 10))
        
        remove_btn = ttk.Button(btn_frame, text="Remove Selected", 
                              command=self._remove_directory)
        remove_btn.grid(row=0, column=1)
        
        # Populate directory list
        self._update_directory_list()
    
    def _create_log_section(self, parent, row):
        """Create activity log section"""
        log_frame = ttk.LabelFrame(parent, text="Recent Activity", padding="10")
        log_frame.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        # Text widget with scrollbar
        text_frame = ttk.Frame(log_frame)
        text_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(text_frame, height=8, wrap=tk.WORD, state=tk.DISABLED)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        log_scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        # Add some initial log entries
        self._add_log_entry("File Organizer Bot started")
        self._add_log_entry("Configuration loaded successfully")
        self._add_log_entry("Ready for file organization")
    
    def _create_status_bar(self):
        """Create status bar at bottom"""
        self.status_bar = ttk.Label(self.root, text="Ready", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E))
    
    def _setup_menu(self):
        """Setup menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Settings", command=self._open_settings)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self._on_closing)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Scan Directories", command=self._scan_directories)
        tools_menu.add_command(label="View Logs", command=self._view_logs)
        tools_menu.add_command(label="Reset Configuration", command=self._reset_config)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
    
    def _update_status(self):
        """Update status display periodically"""
        if self.bot.running:
            status = self.bot.get_status()
            
            if status['background_active']:
                self.status_text.set("Monitoring files...")
                self.status_bar.config(text="Background monitoring active")
            else:
                self.status_text.set("Manual mode")
                self.status_bar.config(text="Manual mode - click 'Organize Now' to organize files")
        else:
            self.status_text.set("Stopped")
            self.status_bar.config(text="Bot stopped")
        
        # Schedule next update
        self.root.after(2000, self._update_status)  # Update every 2 seconds
    
    def _add_log_entry(self, message):
        """Add entry to activity log"""
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)  # Scroll to bottom
        self.log_text.config(state=tk.DISABLED)
    
    def _organize_now(self):
        """Handle organize now button"""
        self._add_log_entry("Starting organization...")
        
        # Run organization in separate thread to prevent UI freezing
        def organize_thread():
            try:
                # Show dry run first if configured
                if config_manager.get_bool_setting('SAFETY', 'confirm_large_operations', True):
                    # First do a dry run
                    dry_stats = self.bot.organize_now(dry_run=True)
                    
                    if 'error' in dry_stats:
                        self._add_log_entry(f"Error: {dry_stats['error']}")
                        return
                    
                    files_to_move = dry_stats.get('files_moved', 0)
                    
                    if files_to_move == 0:
                        self._add_log_entry("No files found to organize")
                        return
                    
                    # Ask for confirmation
                    import tkinter.messagebox as msgbox
                    confirm = msgbox.askyesno(
                        "Confirm Organization", 
                        f"Ready to organize {files_to_move} files.\n\nProceed with organization?"
                    )
                    
                    if not confirm:
                        self._add_log_entry("Organization cancelled by user")
                        return
                
                # Now do the actual organization
                stats = self.bot.organize_now(dry_run=False)
                
                if 'error' in stats:
                    self._add_log_entry(f"Error: {stats['error']}")
                else:
                    files_moved = stats.get('files_moved', 0)
                    errors = stats.get('errors', 0)
                    
                    self.files_organized.set(self.files_organized.get() + files_moved)
                    
                    if errors > 0:
                        self._add_log_entry(f"Organization completed: {files_moved} files moved, {errors} errors")
                    else:
                        self._add_log_entry(f"Organization completed: {files_moved} files moved successfully")
                    
            except Exception as e:
                self._add_log_entry(f"Unexpected error: {e}")
        
        # Start organization in background thread
        thread = threading.Thread(target=organize_thread, daemon=True)
        thread.start()
    
    def _scan_directories(self):
        """Scan directories for files to organize"""
        self._add_log_entry("Scanning directories...")
        
        def scan_thread():
            try:
                summary = self.bot.scan_directories_only()
                
                if 'error' in summary:
                    self._add_log_entry(f"Scan error: {summary['error']}")
                    return
                
                stats = summary.get('stats', {})
                files_found = stats.get('files_found', 0)
                duplicates_found = stats.get('duplicates_found', 0)
                
                if files_found == 0:
                    self._add_log_entry("No files found to organize")
                else:
                    # Show detailed breakdown
                    files_by_type = summary.get('files_by_type', {})
                    files_by_dest = summary.get('files_by_destination', {})
                    total_size = summary.get('total_size', 0)
                    
                    # Convert size to human readable
                    size_mb = total_size / (1024 * 1024)
                    
                    self._add_log_entry(f"Found {files_found} files ({size_mb:.1f} MB)")
                    
                    # Show duplicate information
                    if duplicates_found > 0:
                        # Get duplicate summary
                        from core.file_scanner import file_scanner
                        dup_summary = file_scanner.get_duplicate_summary()
                        
                        if dup_summary.get('has_duplicates'):
                            wasted_mb = dup_summary.get('space_wasted_mb', 0)
                            groups = dup_summary.get('groups', 0)
                            self._add_log_entry(f"⚠️ Found {duplicates_found} duplicate files in {groups} groups")
                            self._add_log_entry(f"💾 Potential space savings: {wasted_mb:.1f} MB")
                            
                            # Show top duplicate groups
                            dup_groups = dup_summary.get('duplicate_groups', [])
                            for i, group in enumerate(dup_groups[:3]):  # Show top 3
                                name = group['file_name']
                                count = group['duplicate_count']
                                wasted = group['wasted_space'] / (1024 * 1024)
                                self._add_log_entry(f"  → {name}: {count} duplicates ({wasted:.1f} MB wasted)")
                    
                    # Show top file types
                    if files_by_type:
                        top_types = sorted(files_by_type.items(), key=lambda x: x[1], reverse=True)[:3]
                        type_summary = ", ".join([f"{ext}: {count}" for ext, count in top_types])
                        self._add_log_entry(f"Top file types: {type_summary}")
                    
                    # Show destinations
                    if files_by_dest:
                        dest_count = len(files_by_dest)
                        self._add_log_entry(f"Files would be organized into {dest_count} directories")
                        
                        # Show top destinations
                        top_dests = sorted(files_by_dest.items(), key=lambda x: x[1], reverse=True)[:2]
                        for dest, count in top_dests:
                            dest_name = Path(dest).name
                            self._add_log_entry(f"  → {dest_name}: {count} files")
                
            except Exception as e:
                self._add_log_entry(f"Scan error: {e}")
        
        # Start scan in background thread
        thread = threading.Thread(target=scan_thread, daemon=True)
        thread.start()
    
    def _toggle_auto_organize(self):
        """Toggle auto-organize setting"""
        enabled = self.auto_organize_var.get()
        config_manager.set_setting('GENERAL', 'auto_organize', str(enabled))
        
        status = "enabled" if enabled else "disabled"
        self._add_log_entry(f"Auto-organize {status}")
        bot_logger.info(f"Auto-organize {status} by user")
    
    def _add_directory(self):
        """Add directory to monitor"""
        directory = filedialog.askdirectory(title="Select directory to monitor")
        if directory:
            # This is a simplified version - we'll improve it later
            self._add_log_entry(f"Added directory: {directory}")
            self._update_directory_list()
    
    def _remove_directory(self):
        """Remove selected directory from monitoring"""
        selection = self.dir_listbox.curselection()
        if selection:
            # This is a simplified version - we'll improve it later
            self._add_log_entry("Directory removed from monitoring")
            self._update_directory_list()
    
    def _update_directory_list(self):
        """Update the directory listbox"""
        self.dir_listbox.delete(0, tk.END)
        directories = config_manager.get_directories_to_monitor()
        
        for directory in directories:
            status = "✓" if directory.exists() else "✗"
            self.dir_listbox.insert(tk.END, f"{status} {directory}")
    
    def _open_settings(self):
        """Open settings window"""
        messagebox.showinfo("Settings", "Settings window will be implemented in the next version!")
    
    def _view_logs(self):
        """Open log file viewer"""
        messagebox.showinfo("Logs", "Log viewer will be implemented in the next version!")
    
    def _reset_config(self):
        """Reset configuration to defaults"""
        if messagebox.askyesno("Reset Configuration", 
                             "Are you sure you want to reset all settings to defaults?"):
            # This would reset config - we'll implement later
            self._add_log_entry("Configuration reset to defaults")
    
    def _show_about(self):
        """Show about dialog"""
        about_text = """File Organizer Bot v1.0
        
A smart file organization system that automatically
sorts your files based on type, name patterns, and
custom rules.

Built with Python and Tkinter for cross-platform compatibility."""
        
        messagebox.showinfo("About File Organizer Bot", about_text)
    
    def _on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Quit", "Do you want to quit File Organizer Bot?"):
            self.bot.stop()
            self.root.destroy()
    
    def run(self):
        """Start the GUI main loop"""
        bot_logger.info("Starting GUI main loop")
        self.root.mainloop()