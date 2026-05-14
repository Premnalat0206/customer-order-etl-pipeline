from pyspark.sql import SparkSession
from src.utils import check_file_exists
from src.logger import get_logger

logger = get_logger(__name__)


def create_spark_session():

    spark = (
        SparkSession.builder
        .appName("customerOrderEtl")
        .getOrCreate()
    )

    logger.info("Spark Session Created Successfully")

    return spark


def read_csv_data(spark, path, logger):

    try:

        if check_file_exists(path, logger):

            df = (
                spark.read
                .csv(
                    path,
                    header=True,
                    inferSchema=True
                )
            )

            row_count = df.count()

            logger.info(f"File read successfully: {path}")
            logger.info(f"Total records loaded: {row_count}")

            return df

        else:

            logger.error(f"File not found: {path}")

            raise FileNotFoundError(f"Missing file: {path}")

    except Exception as e:

        logger.error(f"Error while reading file: {e}")

        raise