import pytest
from validation import null_validation,duplicate_validation,prepare_result,read_table,schema_validation,prepare_source_expected_data,align_dataframes,data_comparison
from config import (catalog,schema,bronze_tables,silver_tables,expected_null_count,expected_duplicate_count,expected_schema_mismatch_count)


#*********null validation**********
@pytest.mark.parametrize("table, config", silver_tables.items())

def test_null_validation(spark, table, config,validation_results):

    df = read_table(spark, table)
    
    for column in config["primary_key"]:

        actual_count,mismatch_df = null_validation(df, column)

        if actual_count != expected_null_count:
            print("Mismatched records:")
            mismatch_df.show(20, truncate=False)
        
        validation_results.append(
                prepare_result(
                    "silver_null_table_validation",
                    table,
                    [column],
                    expected_null_count,
                    actual_count
                ))
        assert actual_count == expected_null_count, \
            f"{table} - {column}: Expected {expected_null_count} NULL records, but found {actual_count}"
    
      
#*********duplicate validation******
@pytest.mark.parametrize("table, config", silver_tables.items())
def test_duplicate_validation(spark, table, config,validation_results):

    df = read_table(spark, table)
    
    duplicate_columns = config["duplicate_columns"]

    actual_count,mismatch_df = duplicate_validation(df, duplicate_columns)

    if actual_count != expected_duplicate_count:
            print("Mismatched records:")
            mismatch_df.show(20, truncate=False)

    validation_results.append(
        prepare_result(
            "silver_table_duplicate_validation",
            table,
            duplicate_columns,
            expected_duplicate_count,
            actual_count
        ))

    assert actual_count == expected_duplicate_count, \
            f"{table} - {config}: Expected {expected_duplicate_count} duplicate records, but found {actual_count}"

#*********schema validation******
@pytest.mark.parametrize("table, config", silver_tables.items())

def test_schema_validation(spark, table, config, validation_results):

    df = read_table(spark, table)

    expected_schema = config["expected_schema"]

    actual_target_schema = dict(df.dtypes)

    actual_count, details = schema_validation(actual_target_schema,expected_schema)

    if actual_count != expected_schema_mismatch_count:
        print("Schema mismatches:")

        for detail in details:
            print(detail)

    validation_results.append(
        prepare_result(
            "silver_table_schema_validation",
            table,
            details,
            expected_schema_mismatch_count,
            actual_count
        )
    )

    assert actual_count == expected_schema_mismatch_count, \
        f"{table}: Expected {expected_schema_mismatch_count} schema mismatches, but found {actual_count}"

# BRONZE TO SILVER ROW COUNT VALIDATION

@pytest.mark.parametrize("table, config", bronze_tables.items())
def test_bronze_silver_row_count_validation(
    spark, table, config, validation_results):

    # Expected target count
    expected_df = prepare_source_expected_data(spark, table, config)

    expected_count = expected_df.count()

    # Actual target count
    target_table = config["target_table"]

    target_config = silver_tables[target_table]

    target_column = target_config["primary_key"][0]

    target_df = read_table(spark, target_table)

    actual_count = target_df.count()

    validation_results.append(
        prepare_result(
            "Bronze_silver_row_count_validation",
            target_table,
            [target_column],
            expected_count,
            actual_count
        )
    )

    assert actual_count == expected_count, \
        f"{target_table}: Expected {expected_count} records, but found {actual_count}"

# BRONZE TO SILVER DATA COMPARISON

@pytest.mark.parametrize("table, config", bronze_tables.items())
def test_bronze_silver_data_comparison(spark, table, config, validation_results):

    # Expected target data
    expected_df = prepare_source_expected_data(spark, table, config)

    # Actual target data
    target_table = config["target_table"]

    target_config = silver_tables[target_table]

    decimal_columns = target_config.get("decimal_columns", [])

    target_df = read_table(spark, target_table)

    # Align DataFrames
    aligned_source_df, aligned_target_df = align_dataframes(
        expected_df,
        target_df,
        decimal_columns
    )

    # Data comparison
    actual_count, details = data_comparison(
        aligned_source_df,
        aligned_target_df
    )

    expected_mismatch_count = 0

    validation_results.append(
        prepare_result(
            "Bronze_silver_data_comparison",
            target_table,
            details,
            expected_mismatch_count,
            actual_count
        )
    )

    assert actual_count == expected_mismatch_count, \
        f"{target_table}: Expected {expected_mismatch_count} data mismatches, but found {actual_count}"

