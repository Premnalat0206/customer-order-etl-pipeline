from pyspark.sql.functions import col


def validate_orders(df):

    invalid_condition = (
        (col("customer_id").isNull()) |
        (col("amount") <= 0)
    )

    invalid_orders_df = df.filter(invalid_condition)

    valid_orders_df = df.filter(~invalid_condition)

    return valid_orders_df, invalid_orders_df