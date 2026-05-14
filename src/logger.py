import logging
from config.config import LOG_FILE_PATH

def get_logger(name = __name__):

    logger = logging.getLogger(name)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        fileHandler = logging.FileHandler(LOG_FILE_PATH)
        fileHandler.setFormatter(formatter)

        StreamHandler = logging.StreamHandler()
        StreamHandler.setFormatter(formatter)

        logger.addHandler(fileHandler)
        logger.addHandler(StreamHandler)
    
    return logger


    
logger = get_logger()

logger.info("Logger working successfully")
# logger = get_logger()


# check_file_exists("data/raw/test.csv", logger)
# print(os.getcwd())

# print(os.path.exists("data/raw/orders.csv"))