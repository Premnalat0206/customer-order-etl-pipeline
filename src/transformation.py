from pyspark.sql.functions import (
    col,
    lower,
    initcap,
    sum,
    count,
    when
)


def standardize_orders(df):

    transformed_df = df.withColumn(
        "category",
        initcap(lower(col("category")))
    )

    return transformed_df


def standardize_customers(df):

    transformed_df = df.withColumn(
        "city",
        initcap(lower(col("city")))
    )

    return transformed_df


def remove_duplicate_orders(df):

    transformed_df = df.dropDuplicates(["order_id"])

    return transformed_df


def join_orders_customers(orders_df, customers_df):

    joined_df = (
        orders_df.alias("o")
        .join(
            customers_df.alias("c"),
            col("o.customer_id") == col("c.customer_id"),
            "left"
        )
    )

    return joined_df


def generate_customer_sales(df):

    sales_df = (
        df.groupBy(
            "customer_name",
            "city"
        )
        .agg(
            count("order_id").alias("total_orders"),
            sum("amount").alias("total_revenue")
        )
    )

    return sales_df


def add_customer_type(df):

    transformed_df = df.withColumn(
        "customer_type",
        when(
            col("total_revenue") > 50000,
            "Premium"
        ).otherwise("Regular")
    )

    return transformed_df


def generate_city_summary(df):

    city_df = (
        df.groupBy("city")
        .agg(
            count("order_id").alias("total_orders"),
            sum("amount").alias("total_sales")
        )
    )

    return city_df