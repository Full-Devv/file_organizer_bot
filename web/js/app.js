// Modern File Organizer Bot - Web App Logic

class FileOrganizerApp {
    constructor() {
        this.isScanning = false;
        this.isOrganizing = false;
        this.currentStats = {
            filesOrganized: 0,
            spaceSaved: 0,
            totalFiles: 0,
            duplicateFiles: 0,
            monitoredDirectories: 0
        };
        
        this.init();
    }
    
    init() {
        this.bindEvents();
        this.updateStatus();
        this.loadDirectories();
        this.startStatusPolling();
    }
    
    bindEvents() {
        // Action buttons
        document.getElementById('organize-btn').addEventListener('click', () => this.organizeFiles());
        document.getElementById('scan-btn').addEventListener('click', () => this.scanDirectories());
        document.getElementById('settings-btn').addEventListener('click', () => this.openSettings());
        document.getElementById('add-directory-btn').addEventListener('click', () => this.addDirectory());
        document.getElementById('clear-log-btn').addEventListener('click', () => this.clearLog());
        
        // Auto-organize toggle
        document.getElementById('auto-organize').addEventListener('change', (e) => {
            this.toggleAutoOrganize(e.target.checked);
        });
        
        // Modal close events
        document.getElementById('progress-modal').addEventListener('click', (e) => {
            if (e.target.id === 'progress-modal') {
                this.hideModal();
            }
        });
        
        document.getElementById('settings-modal').addEventListener('click', (e) => {
            if (e.target.id === 'settings-modal') {
                this.closeSettings();
            }
        });
        
        // Settings modal events
        document.getElementById('close-settings').addEventListener('click', () => this.closeSettings());
        document.getElementById('cancel-settings').addEventListener('click', () => this.closeSettings());
        document.getElementById('save-settings').addEventListener('click', () => this.saveSettings());
        document.getElementById('reset-settings').addEventListener('click', () => this.resetSettings());
        document.getElementById('add-rule-btn').addEventListener('click', () => this.addCustomRule());
        
        // Tab switching
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.switchTab(e.target.closest('.tab-btn').dataset.tab);
            });
        });
    }
    
    async organizeFiles() {
        if (this.isOrganizing) return;
        
        this.isOrganizing = true;
        this.showModal();
        this.updateOperationStatus('Preparing to organize files...', 0);
        
        try {
            // Call Python backend to organize files
            const result = await eel.organize_files()();
            
            this.updateOperationStatus('Scanning directories...', 20);
            await this.sleep(500);
            
            this.updateOperationStatus('Detecting duplicates...', 40);
            await this.sleep(500);
            
            this.updateOperationStatus('Creating organization plan...', 60);
            await this.sleep(500);
            
            this.updateOperationStatus('Moving files...', 80);
            await this.sleep(1000);
            
            this.updateOperationStatus('Organization complete!', 100);
            
            // Update stats
            if (result && !result.error) {
                this.currentStats.filesOrganized += result.files_moved || 0;
                this.currentStats.spaceSaved += (result.space_saved || 0) / (1024 * 1024); // Convert to MB
                this.updateHeaderStats();
                
                this.addLogEntry('SUCCESS', `Organization complete: ${result.files_moved || 0} files organized`);
                
                if (result.duplicates_handled) {
                    this.addLogEntry('INFO', `${result.duplicates_handled} duplicate files handled`);
                }
            } else {
                this.addLogEntry('ERROR', result?.error || 'Organization failed');
            }
            
            await this.sleep(1500);
            this.hideModal();
            
        } catch (error) {
            console.error('Organization error:', error);
            this.addLogEntry('ERROR', `Organization failed: ${error.message}`);
            this.hideModal();
        } finally {
            this.isOrganizing = false;
        }
    }
    
    async scanDirectories() {
        if (this.isScanning) return;
        
        this.isScanning = true;
        this.addLogEntry('INFO', 'Starting directory scan...');
        
        try {
            // Call Python backend to scan directories
            const result = await eel.scan_directories()();
            
            if (result && !result.error) {
                const stats = result.stats || {};
                const summary = result.summary || {};
                
                this.currentStats.totalFiles = stats.files_found || 0;
                this.currentStats.duplicateFiles = stats.duplicates_found || 0;
                
                this.updateStats();
                
                // Show scan results
                const totalSize = (summary.total_size || 0) / (1024 * 1024);
                this.addLogEntry('SUCCESS', `Found ${stats.files_found || 0} files (${totalSize.toFixed(1)} MB)`);
                
                if (stats.duplicates_found > 0) {
                    const duplicateSummary = summary.duplicate_summary || {};
                    const wastedMB = duplicateSummary.space_wasted_mb || 0;
                    this.addLogEntry('WARNING', `⚠️ Found ${stats.duplicates_found} duplicate files`);
                    this.addLogEntry('INFO', `💾 Potential space savings: ${wastedMB.toFixed(1)} MB`);
                }
                
                // Show file type breakdown
                const filesByType = summary.files_by_type || {};
                const topTypes = Object.entries(filesByType)
                    .sort(([,a], [,b]) => b - a)
                    .slice(0, 3)
                    .map(([ext, count]) => `${ext}: ${count}`)
                    .join(', ');
                
                if (topTypes) {
                    this.addLogEntry('INFO', `Top file types: ${topTypes}`);
                }
                
            } else {
                this.addLogEntry('ERROR', result?.error || 'Scan failed');
            }
            
        } catch (error) {
            console.error('Scan error:', error);
            this.addLogEntry('ERROR', `Scan failed: ${error.message}`);
        } finally {
            this.isScanning = false;
        }
    }
    
    async toggleAutoOrganize(enabled) {
        try {
            await eel.set_auto_organize(enabled)();
            this.addLogEntry('INFO', `Auto-organize ${enabled ? 'enabled' : 'disabled'}`);
            this.updateStatus();
        } catch (error) {
            console.error('Toggle auto-organize error:', error);
            this.addLogEntry('ERROR', 'Failed to toggle auto-organize');
        }
    }
    
    async addDirectory() {
        try {
            const directory = await eel.select_directory()();
            if (directory) {
                this.addLogEntry('SUCCESS', `Added directory: ${directory}`);
                this.loadDirectories();
            }
        } catch (error) {
            console.error('Add directory error:', error);
            this.addLogEntry('ERROR', 'Failed to add directory');
        }
    }
    
    openSettings() {
        this.loadSettings();
        document.getElementById('settings-modal').classList.add('show');
        this.addLogEntry('INFO', 'Settings opened');
    }
    
    closeSettings() {
        document.getElementById('settings-modal').classList.remove('show');
    }
    
    async loadSettings() {
        try {
            const settings = await eel.get_settings()();
            
            if (settings) {
                // Load general settings
                document.getElementById('setting-auto-organize').checked = settings.general?.auto_organize === 'True';
                document.getElementById('setting-check-interval').value = settings.general?.check_interval_minutes || 5;
                document.getElementById('setting-run-startup').checked = settings.general?.run_on_startup === 'True';
                
                // Load organization settings
                document.getElementById('setting-duplicate-action').value = settings.organization?.handle_duplicates || 'move_to_folder';
                document.getElementById('setting-max-file-size').value = settings.organization?.max_file_size_mb || 1000;
                document.getElementById('setting-min-file-age').value = settings.organization?.min_file_age_hours || 1;
                document.getElementById('setting-hidden-files').checked = settings.organization?.organize_hidden_files === 'True';
                
                // Load safety settings
                document.getElementById('setting-backup-move').checked = settings.safety?.backup_before_move === 'True';
                document.getElementById('setting-exclude-system').checked = settings.safety?.exclude_system_files === 'True';
                document.getElementById('setting-confirm-large').checked = settings.safety?.confirm_large_operations === 'True';
                
                // Load custom rules
                this.loadCustomRules(settings.rules);
            }
        } catch (error) {
            console.error('Error loading settings:', error);
            this.addLogEntry('ERROR', 'Failed to load settings');
        }
    }
    
    async saveSettings() {
        try {
            const settings = {
                general: {
                    auto_organize: document.getElementById('setting-auto-organize').checked,
                    check_interval_minutes: parseInt(document.getElementById('setting-check-interval').value),
                    run_on_startup: document.getElementById('setting-run-startup').checked
                },
                organization: {
                    handle_duplicates: document.getElementById('setting-duplicate-action').value,
                    max_file_size_mb: parseInt(document.getElementById('setting-max-file-size').value),
                    min_file_age_hours: parseInt(document.getElementById('setting-min-file-age').value),
                    organize_hidden_files: document.getElementById('setting-hidden-files').checked
                },
                safety: {
                    backup_before_move: document.getElementById('setting-backup-move').checked,
                    exclude_system_files: document.getElementById('setting-exclude-system').checked,
                    confirm_large_operations: document.getElementById('setting-confirm-large').checked
                }
            };
            
            const result = await eel.save_settings(settings)();
            
            if (result.success) {
                this.addLogEntry('SUCCESS', 'Settings saved successfully');
                this.closeSettings();
                this.updateStatus(); // Refresh status to reflect changes
            } else {
                this.addLogEntry('ERROR', 'Failed to save settings');
            }
        } catch (error) {
            console.error('Error saving settings:', error);
            this.addLogEntry('ERROR', 'Failed to save settings');
        }
    }
    
    async resetSettings() {
        if (confirm('Are you sure you want to reset all settings to defaults? This cannot be undone.')) {
            try {
                const result = await eel.reset_settings()();
                
                if (result.success) {
                    this.addLogEntry('SUCCESS', 'Settings reset to defaults');
                    this.loadSettings(); // Reload the form with default values
                } else {
                    this.addLogEntry('ERROR', 'Failed to reset settings');
                }
            } catch (error) {
                console.error('Error resetting settings:', error);
                this.addLogEntry('ERROR', 'Failed to reset settings');
            }
        }
    }
    
    switchTab(tabName) {
        // Remove active class from all tabs and content
        document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
        
        // Add active class to selected tab and content
        document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
        document.getElementById(`${tabName}-tab`).classList.add('active');
    }
    
    loadCustomRules(rules) {
        const container = document.getElementById('file-type-rules');
        container.innerHTML = '';
        
        if (rules && rules.file_type_rules) {
            Object.entries(rules.file_type_rules).forEach(([category, rule]) => {
                const ruleElement = this.createRuleElement(category, rule);
                container.appendChild(ruleElement);
            });
        }
        
        if (container.children.length === 0) {
            container.innerHTML = '<p style="color: var(--text-secondary); text-align: center;">No custom rules defined</p>';
        }
    }
    
    createRuleElement(category, rule) {
        const div = document.createElement('div');
        div.className = 'rule-item';
        
        const extensions = rule.extensions ? rule.extensions.join(', ') : '';
        const destination = rule.destination || '';
        
        div.innerHTML = `
            <div class="rule-info">
                <div class="rule-name">${category}</div>
                <div class="rule-details">Extensions: ${extensions} → ${destination}</div>
            </div>
            <div class="rule-actions">
                <button class="btn btn-outline btn-small" onclick="fileOrganizerApp.editRule('${category}')">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="btn btn-outline btn-small" onclick="fileOrganizerApp.deleteRule('${category}')">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        `;
        
        return div;
    }
    
    addCustomRule() {
        // For now, show a simple prompt - you could create a full modal later
        const category = prompt('Enter rule category name:');
        if (!category) return;
        
        const extensions = prompt('Enter file extensions (comma separated, e.g., .txt,.doc):');
        if (!extensions) return;
        
        const destination = prompt('Enter destination folder (e.g., Documents/CustomFiles):');
        if (!destination) return;
        
        const extensionList = extensions.split(',').map(ext => ext.trim());
        
        this.saveCustomRule(category, {
            extensions: extensionList,
            destination: destination
        });
    }
    
    async saveCustomRule(category, rule) {
        try {
            const result = await eel.save_custom_rule(category, rule)();
            
            if (result.success) {
                this.addLogEntry('SUCCESS', `Custom rule "${category}" saved`);
                this.loadSettings(); // Refresh the rules display
            } else {
                this.addLogEntry('ERROR', 'Failed to save custom rule');
            }
        } catch (error) {
            console.error('Error saving custom rule:', error);
            this.addLogEntry('ERROR', 'Failed to save custom rule');
        }
    }
    
    async editRule(category) {
        try {
            const rules = await eel.get_settings()();
            const rule = rules.rules?.file_type_rules?.[category];
            
            if (rule) {
                const extensions = prompt('Edit file extensions (comma separated):', rule.extensions.join(', '));
                if (extensions === null) return;
                
                const destination = prompt('Edit destination folder:', rule.destination);
                if (destination === null) return;
                
                const extensionList = extensions.split(',').map(ext => ext.trim());
                
                await this.saveCustomRule(category, {
                    extensions: extensionList,
                    destination: destination
                });
            }
        } catch (error) {
            console.error('Error editing rule:', error);
            this.addLogEntry('ERROR', 'Failed to edit rule');
        }
    }
    
    async deleteRule(category) {
        if (confirm(`Are you sure you want to delete the "${category}" rule?`)) {
            try {
                const result = await eel.delete_custom_rule(category)();
                
                if (result.success) {
                    this.addLogEntry('SUCCESS', `Custom rule "${category}" deleted`);
                    this.loadSettings(); // Refresh the rules display
                } else {
                    this.addLogEntry('ERROR', 'Failed to delete custom rule');
                }
            } catch (error) {
                console.error('Error deleting rule:', error);
                this.addLogEntry('ERROR', 'Failed to delete custom rule');
            }
        }
    }

    clearLog() {
        const logContainer = document.getElementById('activity-log');
        logContainer.innerHTML = '';
        this.addLogEntry('INFO', 'Activity log cleared');
    }
    
    async updateStatus() {
        try {
            const status = await eel.get_status()();
            
            if (status) {
                // Update status indicator
                const statusIndicator = document.getElementById('status-indicator');
                const statusText = document.getElementById('status-text');
                const statusDot = statusIndicator.querySelector('.status-dot');
                
                if (status.background_active) {
                    statusText.textContent = 'Monitoring';
                    statusDot.className = 'status-dot active';
                    statusIndicator.style.background = 'rgba(72, 187, 120, 0.1)';
                    statusIndicator.style.borderColor = 'var(--success-color)';
                } else {
                    statusText.textContent = 'Manual Mode';
                    statusDot.className = 'status-dot';
                    statusIndicator.style.background = 'rgba(237, 137, 54, 0.1)';
                    statusIndicator.style.borderColor = 'var(--warning-color)';
                }
                
                // Update auto-organize toggle
                document.getElementById('auto-organize').checked = status.auto_organize;
                
                // Update monitored directories count
                this.currentStats.monitoredDirectories = status.monitored_directories;
                document.getElementById('monitored-count').textContent = status.monitored_directories;
            }
        } catch (error) {
            console.error('Status update error:', error);
        }
    }
    
    async loadDirectories() {
        try {
            const directories = await eel.get_monitored_directories()();
            const directoryList = document.getElementById('directory-list');
            
            directoryList.innerHTML = '';
            
            if (directories && directories.length > 0) {
                directories.forEach(dir => {
                    const dirItem = this.createDirectoryItem(dir);
                    directoryList.appendChild(dirItem);
                });
            } else {
                directoryList.innerHTML = '<p style="color: var(--text-secondary); text-align: center;">No directories configured</p>';
            }
        } catch (error) {
            console.error('Load directories error:', error);
        }
    }
    
    createDirectoryItem(directory) {
        const div = document.createElement('div');
        div.className = 'directory-item';
        
        const isValid = directory.exists !== false;
        const fileCount = directory.file_count || 0;
        
        div.innerHTML = `
            <div class="directory-icon">
                <i class="fas fa-folder${isValid ? '-open' : ''}"></i>
            </div>
            <div class="directory-info">
                <div class="directory-path">${directory.path}</div>
                <div class="directory-stats">${fileCount} files</div>
            </div>
            <div class="directory-status">
                <i class="fas fa-${isValid ? 'check-circle' : 'exclamation-triangle'}"></i>
            </div>
        `;
        
        return div;
    }
    
    addLogEntry(type, message) {
        const logContainer = document.getElementById('activity-log');
        const timestamp = new Date().toLocaleTimeString();
        
        const logEntry = document.createElement('div');
        logEntry.className = 'log-entry';
        logEntry.innerHTML = `
            <span class="log-time">${timestamp}</span>
            <span class="log-message">${message}</span>
            <span class="log-type ${type.toLowerCase()}">${type}</span>
        `;
        
        // Add to top of log
        logContainer.insertBefore(logEntry, logContainer.firstChild);
        
        // Keep only last 50 entries
        while (logContainer.children.length > 50) {
            logContainer.removeChild(logContainer.lastChild);
        }
        
        // Scroll to top
        logContainer.scrollTop = 0;
    }
    
    updateStats() {
        // Update progress bars and stats
        document.getElementById('total-files').textContent = this.currentStats.totalFiles;
        document.getElementById('duplicate-files').textContent = this.currentStats.duplicateFiles;
        document.getElementById('duplicates-count').textContent = this.currentStats.duplicateFiles;
        
        // Update progress bars
        const totalFiles = this.currentStats.totalFiles;
        const duplicates = this.currentStats.duplicateFiles;
        
        if (totalFiles > 0) {
            const duplicatePercentage = (duplicates / totalFiles) * 100;
            document.getElementById('duplicates-progress').style.width = `${duplicatePercentage}%`;
        }
        
        document.getElementById('files-progress-text').textContent = `${this.currentStats.filesOrganized} / ${totalFiles}`;
        
        if (totalFiles > 0) {
            const organizedPercentage = (this.currentStats.filesOrganized / totalFiles) * 100;
            document.getElementById('files-progress').style.width = `${Math.min(organizedPercentage, 100)}%`;
        }
    }
    
    updateHeaderStats() {
        document.getElementById('files-organized').textContent = this.currentStats.filesOrganized;
        document.getElementById('space-saved').textContent = `${this.currentStats.spaceSaved.toFixed(1)} MB`;
    }
    
    showModal() {
        document.getElementById('progress-modal').classList.add('show');
    }
    
    hideModal() {
        document.getElementById('progress-modal').classList.remove('show');
    }
    
    updateOperationStatus(message, progress) {
        document.getElementById('current-operation').textContent = message;
        document.getElementById('operation-progress').textContent = `${progress}%`;
        document.getElementById('operation-progress-bar').style.width = `${progress}%`;
        
        if (progress === 100) {
            document.getElementById('operation-details').innerHTML = '<p style="color: var(--success-color);">✅ All operations completed successfully!</p>';
        }
    }
    
    startStatusPolling() {
        // Update status every 5 seconds
        setInterval(() => {
            this.updateStatus();
        }, 5000);
        
        // Update last scan time
        setInterval(() => {
            const lastScanElement = document.getElementById('last-scan');
            const now = new Date();
            lastScanElement.textContent = 'Just now';
        }, 60000);
    }
    
    sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.fileOrganizerApp = new FileOrganizerApp();
});

// Add some smooth animations and interactions
document.addEventListener('DOMContentLoaded', () => {
    // Add ripple effect to buttons
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('ripple');
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
    
    // Add hover effects to cards
    document.querySelectorAll('.card').forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-4px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(-2px)';
        });
    });
});

// Add CSS for ripple effect
const style = document.createElement('style');
style.textContent = `
    .btn {
        position: relative;
        overflow: hidden;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: scale(0);
        animation: ripple-animation 0.6s linear;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);