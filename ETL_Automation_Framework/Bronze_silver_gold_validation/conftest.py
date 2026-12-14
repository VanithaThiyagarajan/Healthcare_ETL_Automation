import pytest
from pyspark.sql import SparkSession
from config import source_files,catalog,schema

@pytest.fixture(scope="module", params=list(source_files))
def source_bronze_data(spark, request):

    bronze_table = request.param
    csv_path = source_files[bronze_table]

    source_df = spark.read.csv(
        csv_path,
        header=True,
        inferSchema=True
    )

    bronze_df = spark.read.table(
        f"{catalog}.{schema}.{bronze_table}"
    )

    return bronze_table, source_df, bronze_df,csv_path

@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder.getOrCreate()


@pytest.fixture(scope="session")
def validation_results(spark):
    results = []

    yield results

    if results:
        result_df = spark.createDataFrame(results)
        result_df.show(n=len(results), truncate=False)