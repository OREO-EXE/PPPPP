
import logging
import psutil

logger = logging.getLogger(__name__)

class SystemMonitor:
    def __init__(self):
        logger.info("Initializing System Monitor...")

    def check_status(self):
        cpu_usage = psutil.cpu_percent()
        memory_info = psutil.virtual_memory()
        
        # logger.debug(f"CPU Usage: {cpu_usage}%")
        # logger.debug(f"Memory Usage: {memory_info.percent}%")
        
        if cpu_usage > 90:
            logger.warning("High CPU usage detected!")
        
        if memory_info.percent > 90:
            logger.warning("High Memory usage detected!")
        
        return {
            "cpu": cpu_usage,
            "memory": memory_info.percent
        }
