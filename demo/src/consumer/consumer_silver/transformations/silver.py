import dlt
from pyspark.sql.functions import col, trim, regexp_replace, length, to_date, when

# Runtime config keys: catalog, target_schema
catalog = spark.conf.get("catalog")
target_schema = spark.conf.get("target_schema")

@dlt.table(
    name="consumer_mv",
    comment="Silver cleansed materialized view of consumer"
)
@dlt.expect_or_drop("valid_consumer", "consumer_id IS NOT NULL")
def consumer_mv():
    # Read from the bronze consumer_mv
    df = dlt.read("consumer_mv")
    
    # Trim string columns
    string_cols = ['name', 'gender', 'email', 'phone', 'address', 'city', 'state', 'country']
    for c in string_cols:
        df = df.withColumn(c, trim(col(c)))
    
    # Phone: digits only, Invalid if fewer than 10
    df = df.withColumn("phone", regexp_replace(col("phone"), r"\D", ""))
    df = df.withColumn("phone", 
                      when(length(col("phone")) >= 10, col("phone"))
                      .otherwise("Invalid"))
    
    # registration_date as yyyy-MM-dd date
    df = df.withColumn("registration_date", to_date(col("registration_date"), "yyyy-MM-dd"))
    
    return df