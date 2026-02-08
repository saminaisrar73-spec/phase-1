"""
Logging configuration for the Todo Console Application.

This module configures the logging infrastructure for the application.
"""
import logging
import sys
from pathlib import Path


def setup_logging():
    """
    Set up the logging configuration for the application.
    """
    # Create logs directory if it doesn't exist
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(logs_dir / "app.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)

# Export the logger for use in other modules
__all__ = ['logger']