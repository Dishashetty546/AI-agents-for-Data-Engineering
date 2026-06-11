import dlt
from pyspark.sql.functions import col

# Runtime config keys: catalog, pipeline_schema, volume, target_schema
catalog = spark.conf.get("catalog")
target_schema = spark.conf.get("target_schema")

@dlt.table(
    name="consumer_mv",
    comment="Materialized view of consumer current state"
)
def consumer_mv():
    # Get only current SCD2 rows, drop operation and ingestion_time, exclude columns starting with __
    return (
        dlt.read("consumer_cdc_stream")
        .filter(col("__is_current") == True)
        .select([col(c) for c in dlt.read("consumer_cdc_stream").columns if c not in ["operation", "ingestion_time"] and not c.startswith("__")])
    )