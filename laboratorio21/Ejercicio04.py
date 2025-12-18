"""4. Crea un programa que permita gestionar libros en una biblioteca usando clases y objetos."""

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True
    
    def prestar(self):
        if self.disponible:
            self.disponible = False
            return True
        return False
    
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return True
        return False
    
    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' - {self.autor} ({self.anio}) - {estado}"


class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanioMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanioMB = tamanioMB
        self.disponible = True
    
    def prestar(self):
        return True
    
    def __str__(self):
        return f"'{self.titulo}' - {self.autor} ({self.anio}) - Digital ({self.formato}, {self.tamanioMB}MB) - Siempre disponible"


class Biblioteca:
    def __init__(self):
        self.libros = []
    
    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"Libro agregado: {libro.titulo}")
    
    def listar_libros(self):
        print("=== LISTADO DE LIBROS EN LA BIBLIOTECA ===")
        if not self.libros:
            print("No hay libros en la biblioteca")
        else:
            for i, libro in enumerate(self.libros, 1):
                print(f"{i}. {libro}")
    
    def buscar_por_autor(self, autor):
        print(f"=== LIBROS DEL AUTOR: {autor} ===")

        encontrados = [libro for libro in self.libros if libro.autor.lower() == autor.lower()]
        if encontrados:
            for libro in encontrados:
                print(f"  - {libro}")
        else:
            print(f"No se encontraron libros del autor '{autor}'")
    
    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                if libro.prestar():
                    print(f"Libro prestado exitosamente: '{libro.titulo}'")
                else:
                    print(f"El libro '{libro.titulo}' no está disponible para préstamo")
                return
            
        print(f"No se encontró el libro '{titulo}' en la biblioteca")

if __name__ == "__main__":
    print("=== EJERCICIO 04 ===")
    
    biblioteca = Biblioteca()
    
    print("\n=== AGREGANDO LIBROS A LA BIBLIOTECA ===")
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
    
    libroDigital1 = LibroDigital("Don Quijote de la Mancha", "Miguel de Cervantes", 1605, "PDF", 2.5)
    libroDigital2 = LibroDigital("Orgullo y prejuicio", "Jane Austen", 1813, "EPUB", 1.8)
    
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)
    biblioteca.agregar_libro(libroDigital1)
    biblioteca.agregar_libro(libroDigital2)
    
    print("\n--- LISTADO INICIAL DE TODOS LOS LIBROS ---")
    biblioteca.listar_libros()
    
    print("\n--- PRESTANDO UN LIBRO FÍSICO ---")
    biblioteca.prestar_libro("1984")
    
    print("\n--- PRESTANDO UN LIBRO DIGITAL 5 VECES ---")
    for i in range(1, 6):
        print(f"\nIntento {i}:")
        biblioteca.prestar_libro("Don Quijote de la Mancha")
    
    print("\n--- INTENTANDO PRESTAR UN LIBRO YA PRESTADO ---")
    biblioteca.prestar_libro("1984")
    
    print("\n--- LISTADO DESPUÉS DE PRÉSTAMOS ---")
    biblioteca.listar_libros()
    
    print("\n--- BUSCANDO LIBROS POR AUTOR ---")
    biblioteca.buscar_por_autor("George Orwell")
    biblioteca.buscar_por_autor("Gabriel García Márquez")
    biblioteca.buscar_por_autor("Miguel de Cervantes")
    
    print("\n--- DEVOLVIENDO LIBRO FÍSICO ---")
    if libro2.devolver():
        print(f"Libro devuelto: '{libro2.titulo}'")
    
    print("\n--- LISTADO FINAL ---")
    biblioteca.listar_libros()