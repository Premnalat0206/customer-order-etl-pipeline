import os

def check_file_exists(path,logger):
    if os.path.exists(path):
        logger.info(f"file found {path}")
        return True
    else:
        logger.error(f"file not found {path}")
        return False
    
def write_parquet(df, output_path, logger):

    try:

        df.write \
            .mode("overwrite") \
            .parquet(output_path)

        logger.info(f"Parquet written successfully: {output_path}")

    except Exception as e:

        logger.error(f"Error while writing parquet: {e}")

        raise