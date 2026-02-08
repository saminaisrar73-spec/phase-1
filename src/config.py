"""
Configuration constants for the Todo Console Application.

This module contains all the configuration constants used throughout the application.
"""
import os
from datetime import datetime

# Application constants
APP_NAME = "Todo Console Application"
APP_VERSION = "1.0.0"

# Task-related constants
MAX_TITLE_LENGTH = int(os.getenv('MAX_TITLE_LENGTH', '100'))
MAX_DESCRIPTION_LENGTH = int(os.getenv('MAX_DESCRIPTION_LENGTH', '500'))

# Default values
DEFAULT_TASK_STATUS = False  # Incomplete by default

# Performance constants
MAX_TASKS_IN_MEMORY = int(os.getenv('MAX_TASKS_IN_MEMORY', '1000'))

# Performance targets
MAX_OPERATION_TIME_MS = int(os.getenv('MAX_OPERATION_TIME_MS', '100'))

# Menu options
MENU_OPTIONS = {
    1: "Add Task",
    2: "View All Tasks",
    3: "Update Task",
    4: "Delete Task",
    5: "Mark Task Complete/Incomplete",
    6: "Exit"
}

# Status indicators
STATUS_COMPLETE = os.getenv('STATUS_COMPLETE', '✓')
STATUS_INCOMPLETE = os.getenv('STATUS_INCOMPLETE', '✗')

# Logging configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
LOG_MAX_SIZE = int(os.getenv('LOG_MAX_SIZE', '10485760'))  # 10MB in bytes

# Environment-specific configuration
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
DEBUG_MODE = os.getenv('DEBUG_MODE', '').lower() in ['1', 'true', 'yes', 'on']