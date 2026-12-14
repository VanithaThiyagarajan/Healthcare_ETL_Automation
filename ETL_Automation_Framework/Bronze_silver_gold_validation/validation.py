from pyspark.sql import functions as F
from config import (catalog,schema,silver_tables,expected_null_count,expected_duplicate_count)


#*********read table********
def read_table(spark, table):

    return spark.read.table(f"{catalog}.{schema}.{table}")

#*****Null count******
def null_validation(df, column):

    null_df = df.filter(F.col(column).isNull())
    
    null_count=null_df.count()

    return null_count, null_df

#*****duplicate_check**************************
def duplicate_validation(df, columns):

    duplicate_df=df.groupBy(columns).count() \
             .filter("count > 1")

    duplicate_count=duplicate_df.count()

    return duplicate_count, duplicate_df


#******schema Validation*********
def schema_validation(actual_target_schema, expected_schema):

    mismatch = []

    # 1. Identify missing columns
    missing_target = set(expected_schema) - set(actual_target_schema)

    # 2. Identify unexpected columns
    unexpected_target = set(actual_target_schema) - set(expected_schema)

    # 3. Identify common columns
    common = set(actual_target_schema) & set(expected_schema)

    # 4. Validate missing columns
    for column in sorted(missing_target):
        mismatch.append(f"Missing in Target: {column}")

    # 5. Validate unexpected columns
    for column in sorted(unexpected_target):
        mismatch.append(f"Unexpected in Target: {column}")

    # 6. Validate data types
    for column in sorted(common):
        if actual_target_schema[column] != expected_schema[column]:
            mismatch.append(
                f"Datatype mismatch: {column}, "
                f"Expected: {expected_schema[column]}, "
                f"Actual: {actual_target_schema[column]}"
            )
    return len(mismatch), mismatch

#bronze to silver row count check***

def prepare_source_expected_data(spark, table, config):

    df = read_table(spark, table)

    column = config["primary_key"][0]
    remove_duplicates = config["remove_duplicates"]
    remove_future_dob = config["remove_future_dob"]

    df = df.filter(F.col(column).isNotNull())

    if remove_duplicates:
        df = df.dropDuplicates()

    if remove_future_dob:
        df = df.filter(
            F.to_date(F.col("date_of_birth"), "yyyy-MM-dd")
            <= F.current_date()
        )

    return df
    
#datatype alignment
def align_dataframes(expected_df, target_df,decimal_columns):

    target_schema = dict(target_df.dtypes)

    comparison_columns = target_df.columns

    expected_df = expected_df.select(
        *[
            F.col(column).cast(datatype).alias(column)
            for column, datatype in target_schema.items()
        ]
    )
    
    for column in decimal_columns:
        expected_df = expected_df.withColumn(column,F.col(column).cast("decimal(18,2)"))
        target_df = target_df.withColumn(column,F.col(column).cast("decimal(18,2)"))
    
    target_df = target_df.select(*comparison_columns)

    return expected_df, target_df

# data comparison
def data_comparison(expected_df, target_df):

    source_mismatch = expected_df.exceptAll(target_df)

    target_mismatch = target_df.exceptAll(expected_df)

    source_mismatch_count = source_mismatch.count()

    target_mismatch_count = target_mismatch.count()

    mismatch_count = (
        source_mismatch_count + target_mismatch_count
    )

    details = [
        f"Expected to Actual mismatch: {source_mismatch_count}",
        f"Actual to Expected mismatch: {target_mismatch_count}"
    ]
    if mismatch_count > 0:

        print("Expected to Actual mismatched records")
        source_mismatch.show(truncate=False)

        print("Actual to Expected mismatched records")
        target_mismatch.show(truncate=False)



    return mismatch_count, details
   

def prepare_result(scenario, table, columns,expected, actual):
                   

    status = "PASS" if expected == actual else "FAIL"

    return {
        "Testscenario": scenario,
        "table": table,
        "validation_column": columns,
        "expected": expected,
        "actual": actual,
        "status": status
    }