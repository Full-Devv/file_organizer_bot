import os
import shutil
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional
from utils.logger import bot_logger
from utils.config_manager import config_manager

class FileScanner:
    def __init__(self):
        self.scanned_files = []
        self.organization_plan = {}
        self.duplicates = {}  # New: stores duplicate file groups
        self.duplicate_stats = {'groups': 0, 'files': 0, 'space_wasted': 0}  # New: duplicate statistics
        self.stats = {
            'files_found': 0,
            'files_organized': 0,
            'files_skipped': 0,
            'duplicates_found': 0,
            'errors': 0
        }
    
    def scan_directories(self) -> Dict:
        """Scan all monitored directories for files to organize"""
        bot_logger.info("Starting directory scan...")
        self.scanned_files = []
        self.duplicates = {}
        self.duplicate_stats = {'groups': 0, 'files': 0, 'space_wasted': 0}
        self.stats = {key: 0 for key in self.stats}
        
        directories = config_manager.get_directories_to_monitor()
        
        if not directories:
            bot_logger.warning("No directories configured for monitoring")
            return self.stats
        
        for directory in directories:
            if directory.exists():
                bot_logger.info(f"Scanning directory: {directory}")
                self._scan_directory(directory)
            else:
                bot_logger.warning(f"Directory not found: {directory}")
        
        # After scanning all files, detect duplicates
        self._detect_duplicates()
        
        bot_logger.info(f"Scan complete: {self.stats['files_found']} files found, {self.stats['duplicates_found']} duplicates detected")
        return self.stats
    
    def _scan_directory(self, directory: Path):
        """Scan a single directory for files"""
        try:
            # Check if we should scan subdirectories
            scan_subdirs = config_manager.get_bool_setting('DIRECTORIES', 'watch_subdirectories', True)
            
            if scan_subdirs:
                # Recursive scan
                for file_path in directory.rglob('*'):
                    if file_path.is_file():
                        self._process_file(file_path)
            else:
                # Only scan direct files
                for file_path in directory.glob('*'):
                    if file_path.is_file():
                        self._process_file(file_path)
                        
        except PermissionError:
            bot_logger.error(f"Permission denied accessing directory: {directory}")
        except Exception as e:
            bot_logger.error(f"Error scanning directory {directory}: {e}")
    
    def _process_file(self, file_path: Path):
        """Process a single file and decide what to do with it"""
        try:
            # Skip hidden files if configured
            if not config_manager.get_bool_setting('ORGANIZATION', 'organize_hidden_files', False):
                if file_path.name.startswith('.'):
                    return
            
            # Skip system files if configured
            if config_manager.get_bool_setting('SAFETY', 'exclude_system_files', True):
                if self._is_system_file(file_path):
                    return
            
            # Check file age - only organize files older than minimum age
            min_age_hours = config_manager.get_int_setting('ORGANIZATION', 'min_file_age_hours', 1)
            if self._is_file_too_new(file_path, min_age_hours):
                return
            
            # Get file info
            file_info = self._get_file_info(file_path)
            self.scanned_files.append(file_info)
            self.stats['files_found'] += 1
            
        except Exception as e:
            bot_logger.error(f"Error processing file {file_path}: {e}")
            self.stats['errors'] += 1
    
    def _get_file_info(self, file_path: Path) -> Dict:
        """Get comprehensive information about a file"""
        try:
            stat_info = file_path.stat()
            file_size = stat_info.st_size
            
            # Check file size limits
            max_file_size = config_manager.get_int_setting('ORGANIZATION', 'max_file_size_mb', 1000) * 1024 * 1024
            if file_size > max_file_size:
                bot_logger.debug(f"Skipping large file: {file_path} ({file_size} bytes)")
                return None
            
            return {
                'path': file_path,
                'name': file_path.name,
                'stem': file_path.stem,
                'suffix': file_path.suffix.lower(),
                'size': file_size,
                'created': datetime.fromtimestamp(stat_info.st_ctime),
                'modified': datetime.fromtimestamp(stat_info.st_mtime),
                'parent': file_path.parent,
                'hash': self._get_file_hash(file_path),
                'is_duplicate': False  # Will be set during duplicate detection
            }
        except Exception as e:
            bot_logger.error(f"Error getting file info for {file_path}: {e}")
            return None
    
    def _get_file_hash(self, file_path: Path) -> str:
        """Calculate MD5 hash of file for duplicate detection"""
        try:
            # Only hash files smaller than 500MB for performance
            file_size = file_path.stat().st_size
            if file_size > 500 * 1024 * 1024:  # 500MB limit
                bot_logger.debug(f"Skipping hash for large file: {file_path} ({file_size} bytes)")
                return None
                
            hash_md5 = hashlib.md5()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception as e:
            bot_logger.error(f"Error calculating hash for {file_path}: {e}")
            return None
    
    def _is_system_file(self, file_path: Path) -> bool:
        """Check if file is a system file that should be excluded"""
        system_extensions = {'.sys', '.dll', '.exe', '.msi', '.tmp', '.log', '.ini', '.bat', '.cmd'}
        system_names = {'thumbs.db', 'desktop.ini', '.ds_store'}
        system_paths = {'windows', 'program files', 'program files (x86)', 'programdata'}
        
        # Check extension
        if file_path.suffix.lower() in system_extensions:
            return True
        
        # Check filename
        if file_path.name.lower() in system_names:
            return True
        
        # Check if in system directory
        try:
            path_parts = [part.lower() for part in file_path.parts]
            if any(sys_path in path_parts for sys_path in system_paths):
                return True
        except:
            pass
        
        return False
    
    def _detect_duplicates(self):
        """Detect duplicate files based on hash values"""
        bot_logger.info("Detecting duplicate files...")
        
        # Group files by hash
        hash_groups = {}
        for file_info in self.scanned_files:
            if file_info and file_info.get('hash'):
                file_hash = file_info['hash']
                if file_hash not in hash_groups:
                    hash_groups[file_hash] = []
                hash_groups[file_hash].append(file_info)
        
        # Find groups with multiple files (duplicates)
        duplicate_count = 0
        total_wasted_space = 0
        
        for file_hash, files in hash_groups.items():
            if len(files) > 1:
                # This is a duplicate group
                self.duplicates[file_hash] = {
                    'files': files,
                    'keep_file': self._choose_best_file(files),
                    'total_size': files[0]['size'],
                    'wasted_space': files[0]['size'] * (len(files) - 1)
                }
                
                # Mark files as duplicates
                for file_info in files:
                    file_info['is_duplicate'] = True
                
                duplicate_count += len(files) - 1  # Don't count the file we're keeping
                total_wasted_space += self.duplicates[file_hash]['wasted_space']
                
                bot_logger.info(f"Found {len(files)} duplicates of {files[0]['name']} (wasting {self.duplicates[file_hash]['wasted_space']} bytes)")
        
        # Update statistics
        self.duplicate_stats = {
            'groups': len(self.duplicates),
            'files': duplicate_count,
            'space_wasted': total_wasted_space
        }
        self.stats['duplicates_found'] = duplicate_count
        
        if self.duplicates:
            space_mb = total_wasted_space / (1024 * 1024)
            bot_logger.info(f"Duplicate detection complete: {len(self.duplicates)} groups, {duplicate_count} duplicate files, {space_mb:.1f} MB wasted space")
        else:
            bot_logger.info("No duplicates found")
    
    def _choose_best_file(self, duplicate_files: List[Dict]) -> Dict:
        """Choose which duplicate file to keep (newest, best location, etc.)"""
        # Priority order:
        # 1. File not in temp/download folders
        # 2. Most recent modification time
        # 3. Shortest path (likely better organized)
        
        temp_folders = {'temp', 'tmp', 'downloads', 'download'}
        
        def file_score(file_info):
            score = 0
            path_lower = str(file_info['path']).lower()
            
            # Prefer files not in temp folders
            if not any(temp in path_lower for temp in temp_folders):
                score += 100
            
            # Prefer newer files (add seconds since epoch, scaled down)
            score += file_info['modified'].timestamp() / 1000000
            
            # Prefer shorter paths (better organized)
            score -= len(str(file_info['path'])) / 1000
            
            return score
        
        best_file = max(duplicate_files, key=file_score)
        bot_logger.debug(f"Chose to keep: {best_file['path']}")
        return best_file
    
    def get_duplicate_summary(self) -> Dict:
        """Get summary of detected duplicates"""
        if not self.duplicates:
            return {'has_duplicates': False}
        
        summary = {
            'has_duplicates': True,
            'groups': self.duplicate_stats['groups'],
            'total_duplicates': self.duplicate_stats['files'],
            'space_wasted': self.duplicate_stats['space_wasted'],
            'space_wasted_mb': self.duplicate_stats['space_wasted'] / (1024 * 1024),
            'duplicate_groups': []
        }
        
        # Add details for each duplicate group
        for file_hash, group in self.duplicates.items():
            group_info = {
                'file_name': group['files'][0]['name'],
                'file_size': group['total_size'],
                'duplicate_count': len(group['files']) - 1,
                'wasted_space': group['wasted_space'],
                'keep_file': str(group['keep_file']['path']),
                'duplicate_files': [str(f['path']) for f in group['files'] if f != group['keep_file']]
            }
            summary['duplicate_groups'].append(group_info)
        
        return summary
    
    def handle_duplicates(self, action: str = 'move_to_folder') -> Dict:
        """Handle detected duplicates according to specified action"""
        if not self.duplicates:
            return {'duplicates_handled': 0, 'space_saved': 0}
        
        handled_count = 0
        space_saved = 0
        
        for file_hash, group in self.duplicates.items():
            duplicate_files = [f for f in group['files'] if f != group['keep_file']]
            
            for file_info in duplicate_files:
                try:
                    if action == 'move_to_folder':
                        self._move_duplicate_to_folder(file_info)
                    elif action == 'delete':
                        self._delete_duplicate(file_info)
                    elif action == 'skip':
                        bot_logger.info(f"Skipping duplicate: {file_info['path']}")
                        continue
                    
                    handled_count += 1
                    space_saved += file_info['size']
                    
                except Exception as e:
                    bot_logger.error(f"Error handling duplicate {file_info['path']}: {e}")
        
        bot_logger.info(f"Handled {handled_count} duplicates, saved {space_saved / (1024 * 1024):.1f} MB")
        return {'duplicates_handled': handled_count, 'space_saved': space_saved}
    
    def _move_duplicate_to_folder(self, file_info: Dict):
        """Move duplicate file to a duplicates folder"""
        duplicates_folder_name = config_manager.rules.get('special_folders', {}).get('duplicates_folder_name', 'Duplicates')
        duplicates_folder = Path.home() / 'Documents' / duplicates_folder_name
        
        # Create duplicates folder if it doesn't exist
        duplicates_folder.mkdir(parents=True, exist_ok=True)
        
        # Move file to duplicates folder
        source_path = file_info['path']
        destination_path = duplicates_folder / file_info['name']
        
        # Handle name conflicts
        if destination_path.exists():
            destination_path = self._resolve_name_conflict(destination_path)
        
        shutil.move(str(source_path), str(destination_path))
        bot_logger.info(f"MOVED DUPLICATE: {source_path} -> {destination_path}")
    
    def _delete_duplicate(self, file_info: Dict):
        """Delete duplicate file (use with caution!)"""
        source_path = file_info['path']
        
        # Safety check - only delete if we're confident it's a duplicate
        if not file_info.get('is_duplicate', False):
            bot_logger.error(f"Refusing to delete non-duplicate file: {source_path}")
            return
        
        try:
            source_path.unlink()
            bot_logger.info(f"DELETED DUPLICATE: {source_path}")
        except Exception as e:
            bot_logger.error(f"Error deleting duplicate {source_path}: {e}")
            raise
    
    def _is_file_too_new(self, file_path: Path, min_age_hours: int) -> bool:
        """Check if file is too new to organize (might still be in use)"""
        try:
            file_time = datetime.fromtimestamp(file_path.stat().st_mtime)
            age_threshold = datetime.now() - timedelta(hours=min_age_hours)
            return file_time > age_threshold
        except:
            return False
    
    def create_organization_plan(self) -> Dict:
        """Create a plan for organizing all scanned files"""
        bot_logger.info("Creating organization plan...")
        self.organization_plan = {}
        
        # Get organization rules
        file_type_rules = config_manager.get_file_type_rules()
        name_pattern_rules = config_manager.get_name_pattern_rules()
        
        for file_info in self.scanned_files:
            if file_info is None:
                continue
                
            destination = self._determine_destination(file_info, file_type_rules, name_pattern_rules)
            
            if destination:
                if destination not in self.organization_plan:
                    self.organization_plan[destination] = []
                self.organization_plan[destination].append(file_info)
        
        bot_logger.info(f"Organization plan created for {len(self.scanned_files)} files")
        return self.organization_plan
    
    def _determine_destination(self, file_info: Dict, file_type_rules: Dict, name_pattern_rules: Dict) -> Optional[Path]:
        """Determine where a file should be moved"""
        file_path = file_info['path']
        
        # First check name patterns (higher priority)
        for category, rule in name_pattern_rules.items():
            patterns = rule.get('patterns', [])
            for pattern in patterns:
                if pattern.lower() in file_info['name'].lower():
                    destination_path = self._resolve_destination_path(rule['destination'])
                    bot_logger.debug(f"File {file_path} matches pattern '{pattern}' -> {destination_path}")
                    return destination_path
        
        # Then check file type rules
        file_extension = file_info['suffix']
        for category, rule in file_type_rules.items():
            extensions = rule.get('extensions', [])
            if file_extension in extensions:
                destination_path = self._resolve_destination_path(rule['destination'])
                bot_logger.debug(f"File {file_path} matches extension '{file_extension}' -> {destination_path}")
                return destination_path
        
        # If no rules match, put in "Needs_Review" folder
        unsure_folder = config_manager.rules.get('special_folders', {}).get('unsure_folder_name', 'Needs_Review')
        destination_path = self._resolve_destination_path(f"Documents/{unsure_folder}")
        bot_logger.debug(f"File {file_path} -> {destination_path} (no rules matched)")
        return destination_path
    
    def _resolve_destination_path(self, destination: str) -> Path:
        """Resolve relative destination path to absolute path"""
        # If destination starts with known folder names, resolve to user folders
        home = Path.home()
        
        if destination.startswith('Documents/'):
            return home / destination
        elif destination.startswith('Pictures/'):
            return home / destination
        elif destination.startswith('Videos/'):
            return home / destination
        elif destination.startswith('Music/'):
            return home / destination
        elif destination.startswith('Downloads/'):
            return home / destination
        else:
            # Default to Documents if path is unclear
            return home / 'Documents' / destination
    
    def execute_organization_plan(self, dry_run: bool = False) -> Dict:
        """Execute the organization plan (actually move files)"""
        if dry_run:
            bot_logger.info("Executing organization plan (DRY RUN - no files will be moved)")
        else:
            bot_logger.info("Executing organization plan...")
        
        execution_stats = {
            'files_moved': 0,
            'files_skipped': 0,
            'directories_created': 0,
            'errors': 0
        }
        
        for destination, files in self.organization_plan.items():
            try:
                # Create destination directory if it doesn't exist
                if not dry_run:
                    if not destination.exists():
                        destination.mkdir(parents=True, exist_ok=True)
                        execution_stats['directories_created'] += 1
                        bot_logger.info(f"Created directory: {destination}")
                
                for file_info in files:
                    try:
                        self._move_file(file_info, destination, dry_run, execution_stats)
                    except Exception as e:
                        bot_logger.error(f"Error moving file {file_info['path']}: {e}")
                        execution_stats['errors'] += 1
                        
            except Exception as e:
                bot_logger.error(f"Error creating destination directory {destination}: {e}")
                execution_stats['errors'] += 1
        
        if dry_run:
            bot_logger.info(f"DRY RUN complete: {execution_stats['files_moved']} files would be moved")
        else:
            bot_logger.info(f"Organization complete: {execution_stats['files_moved']} files moved")
        
        return execution_stats
    
    def _move_file(self, file_info: Dict, destination_dir: Path, dry_run: bool, stats: Dict):
        """Move a single file to its destination"""
        source_path = file_info['path']
        destination_path = destination_dir / file_info['name']
        
        # Handle file name conflicts
        if destination_path.exists():
            destination_path = self._resolve_name_conflict(destination_path)
        
        if dry_run:
            bot_logger.info(f"WOULD MOVE: {source_path} -> {destination_path}")
            stats['files_moved'] += 1
        else:
            # Backup original if configured
            if config_manager.get_bool_setting('SAFETY', 'backup_before_move', True):
                # Simple backup: just log the operation for now
                bot_logger.log_file_operation("MOVE", str(source_path), str(destination_path))
            
            # Perform the actual move
            shutil.move(str(source_path), str(destination_path))
            bot_logger.info(f"MOVED: {source_path} -> {destination_path}")
            stats['files_moved'] += 1
    
    def _resolve_name_conflict(self, destination_path: Path) -> Path:
        """Resolve filename conflicts by adding numbers"""
        base = destination_path.stem
        suffix = destination_path.suffix
        parent = destination_path.parent
        counter = 1
        
        while destination_path.exists():
            new_name = f"{base}_{counter}{suffix}"
            destination_path = parent / new_name
            counter += 1
        
        return destination_path
    
    def get_scan_summary(self) -> Dict:
        """Get summary of the last scan"""
        return {
            'stats': self.stats,
            'files_by_type': self._get_files_by_type(),
            'files_by_destination': self._get_files_by_destination(),
            'total_size': sum(f.get('size', 0) for f in self.scanned_files if f)
        }
    
    def _get_files_by_type(self) -> Dict:
        """Get count of files grouped by extension"""
        type_counts = {}
        for file_info in self.scanned_files:
            if file_info:
                ext = file_info['suffix'] or 'no_extension'
                type_counts[ext] = type_counts.get(ext, 0) + 1
        return type_counts
    
    def _get_files_by_destination(self) -> Dict:
        """Get count of files grouped by destination"""
        dest_counts = {}
        for destination, files in self.organization_plan.items():
            dest_counts[str(destination)] = len(files)
        return dest_counts

# Global scanner instance
file_scanner = FileScanner()