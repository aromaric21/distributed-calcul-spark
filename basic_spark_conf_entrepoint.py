from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("MonAppSpark")   # Nom de l'application
    .master("local[*]")       # Mode local, tous les cœurs (ex. "local[4]" pour 4 cœurs)
    # Configuration de la mémoire
    .config("spark.driver.memory", "4g")     # Mémoire du driver
    .config("spark.executor.memory", "8g")   # Mémoire de chaque executor
    # Ajoutez ici d'autres .config(...) si besoin
    .getOrCreate()            # Crée ou récupère la session Spark
)