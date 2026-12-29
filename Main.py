from math import dist
from statistics import mean 

train = [
    (1.4, 0.2, "setosa"),
    (1.6, 0.4, "setosa"),
    (1.5, 0.3, "setosa"),

    (4.0, 1.2, "versicolor"),
    (4.5, 1.5, "versicolor"),
    (4.7, 1.5, "versicolor"),

    (5.1, 1.9, "virginica"),
    (5.8, 2.2, "virginica"),
    (5.6, 2.1, "virginica")
]

print("Training dataset: ")

for flower in train:
    print(flower)

print("total flowers:", len(train))


centers = {}

species_list = ["setosa", "versicolor", "virginica"]

for species in species_list:
    lengths = []
    widths =[]
    for length, width, label in train:
        if label == species:
            lengths.append(length)
            widths.append(width)

    avg_length = mean(lengths)
    avg_width = mean(widths)
    centers[species]=(avg_length, avg_width)

print("Trained models")
for species, center in centers.items():
    print(species, center)
