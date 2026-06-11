import dlt
from pyspark.sql.functions import col

# Runtime config keys: catalog, pipeline_schema, volume, target_schema
catalog = spark.conf.get("catalog")
pipeline_schema = spark.conf.get("pipeline_schema")
volume = spark.conf.get("volume")

source_path = f"/Volumes/{catalog}/{pipeline_schema}/{volume}/consumer/"

@dlt.view
def consumer_raw_stream():
    return spark.readStream.format("cloudFiles").option("cloudFiles.format", "json").load(source_path)

dlt.create_streaming_table("consumer_cdc_stream")

dlt.apply_changes(
    target = "consumer_cdc_stream",
    source = "consumer_raw_stream",
    keys = ["consumer_id"],
    sequence_by = col("ingestion_time"),
    action_col = "operation",
    action_map = {"delete": "DELETE"},
    stored_as = "SCD type 2"
)