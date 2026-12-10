from spark_sql import spark

# Charger un fichier CSV
csv_df = spark.read.csv("chemin/vers/fichier.csv", header=True, inferSchema=True)

# Charger un fichier JSON
json_df = spark.read.json("chemin/vers/fichier.json")

# Charger un fichier Parquet
parquet_df = spark.read.parquet("chemin/vers/fichier.parquet")

csv_df.createOrReplaceTempView("ma_table")
result = spark.sql("SELECT colonne, AVG(valeur) FROM ma_table GROUP BY colonne")
result.show()