import logging
import sys

def setup_logger(name: str = "AgenticTRD", level: int = logging.INFO) -> logging.Logger:
    """
    Sets up a logger with the specified name and level.
    
    Args:
        name (str): The name of the logger.
        level (int): The logging level (default: logging.INFO).
        
    Returns:
        logging.Logger: The configured logger instance.
    """
    logger = logging.getLogger(name)
    
    # Prevent adding multiple handlers if the logger is already configured
    if not logger.handlers:
        logger.setLevel(level)
        
        # Create console handler
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Add formatter to handler
        handler.setFormatter(formatter)
        
        # Add handler to logger
        logger.addHandler(handler)
        
    return logger
