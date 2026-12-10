from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum
import random
import time

# Start measuring time
start_time = time.time()

# Spark configuration
spark = (((SparkSession.Builder()
         .appName("Simple Spark Job"))
         .master("local[2]"))
         .getOrCreate())

# Creation d'un DataFrame à partir d'une liste de tuples
data = [(random.randint(0, 10), random.randint(10, 10000)) for _ in range(1000000)]
df = spark.createDataFrame(data, schema=["key", "value"])


# Repartition the DataFrame into 4 partitions
df = df.repartition(4)

# Check the number of partitions
print(f"Number of partitions: {df.rdd.getNumPartitions()}")

# Partition sizes
partition_sizes = df.rdd.glom().map(len).collect()
print(f"Size of partitions: {partition_sizes}")

# Transformation etroite : Filtrer les paires avec les clés paires
filtered_df = df.filter(col("key") % 2 == 0)


#Transformation large : Réduire par clé(nécessite un shuffle)
# Ici, nous utilisons groupBy et agg pour effectuer une agrégation
reduced_df = filtered_df.groupBy("key").agg(sum("value").alias("total_value"))

# Action : Collecter les résultats
result = reduced_df.collect()

# Afficher les resultats
print("Résultats :")
for row in result:
    print(f"Clé : {row['key']}, Valeur total : {row['total_value']}")

# End measuring time
end_time = time.time()
excution_time = end_time - start_time
print(f"Execution time: {excution_time} seconds")

# Affichage du lien vers l'interface web de spark pour visualiser le DAG
print("Ouvrez votre navigateur et acceder à http://localhost:4040 pour visualiser le DAG.")

# Garder la session Spark active pour explorer l'interface web
input("Appuyer sur Entrée pour arrêter la session Spart...")

# Arrêt de la session Spark
spark.stop()