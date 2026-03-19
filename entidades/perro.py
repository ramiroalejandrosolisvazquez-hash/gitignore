from exceptions.perro_error import PerroError
class Perro:


    def __init__(self, nombre: str, edad:str ,color: str, onomatopeya: str ):
        self.nombre = nombre
        self.edad = edad
        self.color = color
        self.onomatopeya = onomatopeya
    
    def edad(self) -> str:
        if self.onomatopeya != 'miau':
         raise PerroError("Este perro que tienes es muy mayor")
        return f"Hola, {self.edad}, muy mayor."
    
    
