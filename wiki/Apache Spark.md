# Apache Spark
*Created: 2023-10-27 | Tags: big data, distributed processing, analytics, data science*

## Summary
Apache Spark is an open-source, distributed processing system used for big data workloads. It provides high-performance in-memory processing for various data tasks, including ETL, batch processing, stream processing, machine learning, and graph processing. Spark is known for its speed, ease of use, and versatility across different data sources and environments.

## Details
Apache Spark extends the MapReduce model to efficiently use in-memory computation, which significantly speeds up data processing. Its core abstraction is the Resilient Distributed Dataset (RDD), a fault-tolerant collection of elements that can be operated on in parallel. Later versions introduced DataFrames and Datasets, which provide more optimized and structured ways to work with data.

Key components of Apache Spark include:
*   **Spark Core**: The base engine that provides distributed task dispatching, scheduling, and I/O functionalities. It includes RDDs, which are fundamental to Spark's architecture.
*   **Spark SQL**: A module for working with structured data using SQL queries or a DataFrame API. It allows Spark to act as a distributed SQL query engine.
*   **Spark Streaming**: Enables processing of live streams of data. It ingests data in mini-batches and performs RDD transformations on them.
*   **MLlib (Machine Learning Library)**: A scalable machine learning library that provides tools for common machine learning tasks like classification, regression, clustering, and collaborative filtering.
*   **GraphX**: A library for graphs and graph-parallel computation. It provides an API for expressing graph computation that can span across user-defined graphs.

Spark can run on various cluster managers, including Apache Mesos, Hadoop YARN, or its own standalone scheduler. It can access data from diverse data sources like HDFS, Apache Cassandra, Apache HBase, Amazon S3, and more.

## References / Code
*   [Apache Spark Official Website](https://spark.apache.org/)
*   [[Big Data]]
*   [[Hadoop]]
*   [[Data Processing]]
*   [[Machine Learning]]
