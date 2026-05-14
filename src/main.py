from src.logger import get_logger

from src.ingestion import (
    create_spark_session,
    read_csv_data
)

from src.transformation import (
    standardize_orders,
    standardize_customers,
    remove_duplicate_orders,
    join_orders_customers,
    generate_customer_sales,
    add_customer_type,
    generate_city_summary
)

from src.validation import validate_orders

from src.utils import write_parquet

from config.config import (
    ORDERS_PATH,
    CUSTOMERS_PATH,
    CUSTOMER_SALES_OUTPUT_PATH,
    CITY_SUMMARY_OUTPUT_PATH,
    INVALID_RECORDS_OUTPUT_PATH
)


def main():

    logger = get_logger(__name__)

    try:

        logger.info("Pipeline Started")

        # Create Spark Session
        spark = create_spark_session()

        # Read Orders Dataset
        orders_df = read_csv_data(
            spark,
            ORDERS_PATH,
            logger
        )

        # Read Customers Dataset
        customers_df = read_csv_data(
            spark,
            CUSTOMERS_PATH,
            logger
        )

        # Standardize Data
        orders_df = standardize_orders(
            orders_df
        )

        customers_df = standardize_customers(
            customers_df
        )

        logger.info("Data Standardization Completed")

        # Remove Duplicate Orders
        orders_df = remove_duplicate_orders(
            orders_df
        )

        logger.info("Duplicate Removal Completed")

        # Validate Orders
        valid_orders_df, invalid_orders_df = validate_orders(
            orders_df
        )

        logger.info("Order Validation Completed")

        # Join Orders and Customers
        joined_df = join_orders_customers(
            valid_orders_df,
            customers_df
        )

        logger.info("Orders and Customers Joined Successfully")

        # Generate Customer Sales
        customer_sales_df = generate_customer_sales(
            joined_df
        )

        logger.info("Customer Sales Generated")

        # Add Customer Type
        customer_sales_df = add_customer_type(
            customer_sales_df
        )

        logger.info("Customer Type Added")

        # Generate City Summary
        city_summary_df = generate_city_summary(
            joined_df
        )

        logger.info("City Summary Generated")

        # Write Outputs
        write_parquet(
            customer_sales_df,
            CUSTOMER_SALES_OUTPUT_PATH,
            logger
        )

        write_parquet(
            city_summary_df,
            CITY_SUMMARY_OUTPUT_PATH,
            logger
        )

        write_parquet(
            invalid_orders_df,
            INVALID_RECORDS_OUTPUT_PATH,
            logger
        )

        logger.info("All Outputs Written Successfully")

        logger.info("Pipeline Completed Successfully")

    except Exception as e:

        logger.error(f"Pipeline Failed : {e}")

        raise


if __name__ == "__main__":
    main()