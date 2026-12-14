from validation import prepare_result,schema_validation,data_comparison
from config import expected_schema_mismatch_count,bronze_technical_columns


def test_source_bronze_row_count(source_bronze_data, validation_results):

    bronze_table, source_df, bronze_df, csv_path = source_bronze_data

    expected_count = source_df.count()

    actual_count = bronze_df.count()

    validation_results.append(prepare_result(
            "Source_bronze_row_count_validation",
            bronze_table,
            [csv_path],
            expected_count,
            actual_count
        )
    )

    assert actual_count == expected_count, \
        f"{bronze_table}: Expected {expected_count} records, but found {actual_count}"

def test_source_bronze_schema_validation(source_bronze_data, validation_results):

    bronze_table, source_df, bronze_df, csv_path = source_bronze_data

    technical_columns = bronze_technical_columns.get(bronze_table, [])

    expected_schema = dict(source_df.dtypes)

    actual_target_schema = dict(bronze_df.drop(*technical_columns).dtypes)

    actual_mismatch_count, mismatch = schema_validation(actual_target_schema,expected_schema)


    if actual_mismatch_count != expected_schema_mismatch_count:
        print("Schema mismatches:")

        for detail in mismatch:
            print(detail)

    validation_results.append(
        prepare_result(
            "source_bronze_table_schema_validation",
            bronze_table,
            mismatch,
            expected_schema_mismatch_count,
            actual_mismatch_count
        )
    )
    assert actual_mismatch_count == expected_schema_mismatch_count, \
        f"{bronze_table}: Expected {expected_schema_mismatch_count} schema mismatches, but found {actual_mismatch_count}"

def test_source_bronze_data_comparison(source_bronze_data, validation_results):

    bronze_table, source_df, bronze_df, csv_path = source_bronze_data

    technical_columns = bronze_technical_columns.get(bronze_table, [])

    actual_df = bronze_df.drop(*technical_columns)

    expected_df = source_df.select(*actual_df.columns)

    # Data comparison
    actual_count, details = data_comparison(actual_df,expected_df)

    expected_mismatch_count = 0

    validation_results.append(
        prepare_result(
            "source_bronze_table_data_comparison",
            bronze_table,
            [csv_path],
            expected_mismatch_count,
            actual_count
        )
    )
    assert actual_count == expected_mismatch_count, \
        f"{bronze_table}: Expected {expected_mismatch_count} data mismatches, but found {actual_count}"