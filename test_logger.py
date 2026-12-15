
import logging
import src.logger as logger

logging.info("TEST 1: Logging is working")
logging.warning("TEST 2: Warning message")
logging.error("TEST 3: Error message")

print("Log file location:", logger.LOG_FILE_PATH)
print("Test completed")
