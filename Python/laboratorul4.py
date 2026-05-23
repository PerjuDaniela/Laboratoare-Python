# 1. Crearea clasei Pet cu gettere și settere

class Pet:

    # Constructorul clasei
    def __init__(self, name, breed, age):

        # Atribute private
        self._name = name
        self._breed = breed
        self._age = age


    # Getter pentru nume
    @property
    def name(self):
        return self._name


    # Setter pentru nume
    @name.setter
    def name(self, value):
        self._name = value


    # Getter pentru rasă
    @property
    def breed(self):
        return self._breed


    # Setter pentru rasă
    @breed.setter
    def breed(self, value):
        self._breed = value


    # Getter pentru vârstă
    @property
    def age(self):
        return self._age


    # Setter pentru vârstă
    @age.setter
    def age(self, value):
        self._age = value


# Crearea obiectului
pet = Pet("Lara", "Cat", 3)

print(pet.name)

# Modificarea vârstei
pet.age = 4

print(pet.age)



# 2. Moștenirea claselor Cat și Dog

class Cat(Pet):

    # Constructorul clasei Cat
    def __init__(self, name, breed, age, favorite_toy):

        # Apelăm constructorul clasei de bază
        super().__init__(name, breed, age)

        # Atribut nou pentru pisică
        self._favorite_toy = favorite_toy


    # Getter pentru jucăria preferată
    @property
    def favorite_toy(self):
        return self._favorite_toy


    # Setter pentru jucăria preferată
    @favorite_toy.setter
    def favorite_toy(self, value):
        self._favorite_toy = value


    # Metodă pentru joacă
    def play(self):
        return f"{self.name} plays with {self.favorite_toy}"


class Dog(Pet):

    # Constructorul clasei Dog
    def __init__(self, name, breed, age, trick):

        # Apelăm constructorul clasei de bază
        super().__init__(name, breed, age)

        # Atribut nou pentru câine
        self._trick = trick


    # Getter pentru truc
    @property
    def trick(self):
        return self._trick


    # Setter pentru truc
    @trick.setter
    def trick(self, value):
        self._trick = value


    # Metodă pentru executarea trucului
    def perform_trick(self):
        return f"{self.name} performs the trick: {self.trick}"


# Crearea obiectelor
cat = Cat("Lara", "Cat", 3, "ball")
dog = Dog("Rex", "Dog", 5, "wags its tail")

print(cat.name)

# Modificarea jucăriei preferate
cat.favorite_toy = "string"

print(cat.play())

print(dog.name)

print(dog.perform_trick())



# 3. Polimorfism și metoda sound()

class Pet:

    # Constructorul clasei
    def __init__(self, name, breed, age):

        self._name = name
        self._breed = breed
        self._age = age


    # Getter pentru nume
    @property
    def name(self):
        return self._name


    # Metodă abstractă
    def sound(self):

        # Va fi redefinită în clasele copil
        raise NotImplementedError(
            "Metoda sound trebuie redefinită în clasa copil."
        )


class Cat(Pet):

    # Constructorul clasei Cat
    def __init__(self, name, breed, age, favorite_toy="ball"):

        # Apelăm constructorul clasei de bază
        super().__init__(name, breed, age)

        self._favorite_toy = favorite_toy


    # Proprietate pentru sunet
    @property
    def sound(self):

        # Sunet specific pisicii
        return f"{self.name} says: Meow!"


class Dog(Pet):

    # Constructorul clasei Dog
    def __init__(self, name, breed, age, trick="sit"):

        # Apelăm constructorul clasei de bază
        super().__init__(name, breed, age)

        self._trick = trick


    # Proprietate pentru sunet
    @property
    def sound(self):

        # Sunet specific câinelui
        return f"{self.name} says: Woof!"


# Crearea obiectelor
cat = Cat("Lara", "Cat", 3)
dog = Dog("Rex", "Dog", 5)

# Afișarea sunetelor
print(cat.sound)

print(dog.sound)