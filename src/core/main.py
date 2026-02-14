
import time
import logging
from src.core.system_monitor import SystemMonitor

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting EdgeSight AI System...")
    
    monitor = SystemMonitor()
    
    try:
        while True:
            # Main Event Loop
            monitor.check_status()
            logger.info("System heartbeat...")
            
            # TODO: 
            # 1. Capture Frame (Vision)
            # 2. Run Inference (Vision)
            # 3. Aggregates Sensors (Sensors)
            # 4. Reason (Reasoning)
            # 5. Act (Output)
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        logger.info("Shutting down EdgeSight AI System...")
    except Exception as e:
        logger.exception(f"An unhandled exception occurred: {e}")

if __name__ == "__main__":
    main()
