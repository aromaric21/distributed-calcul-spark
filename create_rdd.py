# Créer un RDD à partir d'une liste de nombres
from pyspark.shell import sc

rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Appliquer des transformations
rdd_mapped = rdd.map(lambda x: x * 2)       # Transformation 1 : Multiplier chaque élément par 2
rdd_filtered = rdd_mapped.filter(lambda x: x > 10)  # Transformation 2 : Filtrer les éléments > 10
rdd_grouped = rdd_filtered.groupBy(lambda x: x % 2)  # Transformation 3 : Grouper par pair/impair

# Appeler une action
result = rdd_grouped.count()  # Action : Compter le nombre de groupes