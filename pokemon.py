class Pokemon:

    def __init__(self, nombre, tipo, nivel=5):
        self.nombre = nombre
        self.tipo = tipo
        self.nivel = nivel

    def entrenar(self):
        self.nivel += 1
        print(f"¡{self.nombre} ha entrenado duro! Su nivel subió a {self.nivel}.")

    def atacar(self, movimiento):
        print(f"¡{self.nombre} (Tipo: {self.tipo}) usó {movimiento}!")


pokemon_1 = Pokemon("Pikachu", "Eléctrico", 12)
pokemon_2 = Pokemon("Charmander", "Fuego")  


print("--- Estado Inicial ---")
print(f"Pokémon 1: {pokemon_1.nombre} | Nivel: {pokemon_1.nivel}")
print(f"Pokémon 2: {pokemon_2.nombre} | Nivel: {pokemon_2.nivel}\n")

print("--- Acciones de los Pokémon ---")
pokemon_1.atacar("Impactrueno")
pokemon_2.entrenar()
pokemon_2.atacar("Ascuas")