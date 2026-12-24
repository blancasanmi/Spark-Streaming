## Spark Streaming — Kafka to Spark Pipeline (Introduction Lab)
from pyspark.sql import SparkSession
from pyspark.sql.functions import get_json_object

def main():
    """
    Main entry point of the Spark Streaming application.
    """

    # TODO 2: Create a SparkSession
    spark = (
    SparkSession.builder
    .appName("Spark Kafka Stream App")
    .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN") # I add this to reduce the amount of log output for clarity


    # TODO 3: Define Kafka connection parameters
    kafka_servers = "localhost:9092"
    kafka_topic = "spark_topic"   

    # TODO 4: Read data from Kafka as a streaming DataFrame
    df = (
        spark.readStream
        .format("kafka")
        .option("kafka.bootstrap.servers", kafka_servers)
        .option("subscribe", kafka_topic)
        .load()
    )


    # TODO 5: Inspect the schema of the streaming DataFrame
    df.printSchema()


    # TODO 6: Convert the Kafka message value from bytes to string
    df = df.select(df["key"], df["value"].cast("string"))

    # TODO 7: Apply a simple transformation
    amount_df = df.withColumn("amount", get_json_object(df["value"], "$.amount").cast("double"))
    amount_50 = amount_df.filter(amount_df["amount"] > 50)

    # TODO 8: Write the streaming output
    query = (
        amount_50.writeStream
        .outputMode("append")
        .format("console")
        .start()
    )


    # TODO 9: Keep the streaming query running
    query.awaitTermination()


    # TODO 10: Gracefully stop the Spark session
    spark.stop()



if __name__ == "__main__":
    main()
