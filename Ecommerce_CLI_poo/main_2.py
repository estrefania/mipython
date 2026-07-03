import datetime

# --- 1. EXCEPCIONES PERSONALIZADAS ---
class ProductoNoEncontradoError(Exception):
    pass

class CantidadInvalidaError(Exception):
    pass

# --- 2. CLASES DE ESTRUCTURA ---
class Producto:
    def __init__(self, id_prod, nombre, categoria, precio):
        self.id = id_prod
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id} | {self.nombre} ({self.categoria}) - ${self.precio}"

class Catalogo:
    def __init__(self):
        self.productos = []
        self.cargar_desde_archivo()

    def agregar_producto(self, producto):
        self.productos.append(producto)
        self.guardar_en_archivo()

    def listar_productos(self):
        if not self.productos:
            print("\nEl catálogo está vacío.")
        for p in self.productos:
            print(p)

    def buscar_por_id(self, id_prod):
        for p in self.productos:
            if p.id == id_prod:
                return p
        raise ProductoNoEncontradoError(f"Error: No existe el producto con ID {id_prod}")

    def eliminar_producto(self, id_prod):
        p = self.buscar_por_id(id_prod)
        self.productos.remove(p)
        self.guardar_en_archivo()

    def guardar_en_archivo(self):
        with open("catalogo.txt", "w") as f:
            for p in self.productos:
                f.write(f"{p.id},{p.nombre},{p.categoria},{p.precio}\n")

    def cargar_desde_archivo(self):
        try:
            with open("catalogo.txt", "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 4:
                        self.productos.append(Producto(datos[0], datos[1], datos[2], float(datos[3])))
        except FileNotFoundError:
            pass # Si no existe, inicia vacío


class Carrito:
    def __init__(self):
        self.items = [] # Lista de diccionarios {'producto': p, 'cantidad': c}

    def agregar(self, producto, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad debe ser mayor a 0.")
        self.items.append({'producto': producto, 'cantidad': cantidad})

    def calcular_total(self):
        return sum(item['producto'].precio * item['cantidad'] for item in self.items)

    def mostrar(self):
        print("\n--- Tu Carrito ---")
        for item in self.items:
            p = item['producto']
            c = item['cantidad']
            print(f"{p.nombre} x{c} - Subtotal: ${p.precio * c}")
        print(f"TOTAL A PAGAR: ${self.calcular_total()}")

# --- 3. USUARIOS Y ROLES (HERENCIA) ---
class Usuario:
    def __init__(self, username):
        self.username = username

class Admin(Usuario):
    def menu(self, catalogo):
        while True:
            print("\n--- MENÚ ADMIN ---")
            print("1. Listar productos\n2. Crear producto\n3. Eliminar producto\n4. Salir")
            opcion = input("Seleccione: ")
            
            if opcion == "1":
                catalogo.listar_productos()
            elif opcion == "2":
                id_p = input("ID: ")
                nom = input("Nombre: ")
                cat = input("Categoría: ")
                pre = float(input("Precio: "))
                catalogo.agregar_producto(Producto(id_p, nom, cat, pre))
            elif opcion == "3":
                id_p = input("ID a eliminar: ")
                try:
                    catalogo.eliminar_producto(id_p)
                    print("Producto eliminado.")
                except ProductoNoEncontradoError as e:
                    print(e)
            elif opcion == "4":
                break

class Cliente(Usuario):
    def __init__(self, username):
        super().__init__(username)
        self.carrito = Carrito()

    def menu(self, catalogo):
        while True:
            print("\n--- MENÚ CLIENTE ---")
            print("1. Ver catálogo\n2. Agregar al carrito\n3. Ver carrito y comprar\n4. Salir")
            opcion = input("Seleccione: ")

            if opcion == "1":
                catalogo.listar_productos()
            elif opcion == "2":
                id_p = input("ID del producto: ")
                try:
                    p = catalogo.buscar_por_id(id_p)
                    cant = int(input("Cantidad: "))
                    self.carrito.agregar(p, cant)
                    print("Agregado con éxito.")
                except (ProductoNoEncontradoError, CantidadInvalidaError, ValueError) as e:
                    print(e)
            elif opcion == "3":
                if not self.carrito.items:
                    print("El carrito está vacío.")
                else:
                    self.carrito.mostrar()
                    confirmar = input("¿Confirmar compra? (s/n): ")
                    if confirmar.lower() == 's':
                        self.confirmar_compra()
                        break
            elif opcion == "4":
                break

    def confirmar_compra(self):
        total = self.carrito.calcular_total()
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("ordenes.txt", "a") as f:
            f.write(f"Fecha: {fecha} | Usuario: {self.username} | Total: ${total}\n")
        print(f"Compra realizada por ${total}. Registro guardado.")
        self.carrito.items = [] # Vaciar carrito 
     
def menu(self, catalogo):
    while True:
        opcion = input("1. Ver catálogo\n2. Agregar al carrito\n3. Comprar y Pagar\n4. Salir\nSeleccione: ")
        
        if opcion == "1":
            catalogo.mostrar_productos()
        elif opcion == "2":
            # Lógica para agregar que ya debes tener
            pass
        elif opcion == "3":
            # Aquí conectamos tu función de la imagen
            self.confirmar_compra() 
        elif opcion == "4":
            print("Saliendo del menú de cliente...")
            break   



# --- 4. APLICACIÓN PRINCIPAL ---
def main():
    tienda_catalogo = Catalogo()
    print("Bienvenido al Ecommerce")
    rol = input("¿Ingresar como ADMIN o CLIENTE?: ").strip().upper()

    if rol == "ADMIN":
        user = Admin("Admin_System")
        user.menu(tienda_catalogo)
    elif rol == "CLIENTE":
        nom = input("Tu nombre: ")
        user = Cliente(nom)
        user.menu(tienda_catalogo)
    else:
        print("Rol no válido.")

if __name__ == "__main__":
    main()