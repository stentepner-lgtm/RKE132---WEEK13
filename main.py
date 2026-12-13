from animal import Animal, Cat, Dog

my_cat = Cat("Fluffy")
my_dog = Dog("Rex")

neighbour_dog = Dog("Karl")

my_dog.dog_sees(neighbour_dog)
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)