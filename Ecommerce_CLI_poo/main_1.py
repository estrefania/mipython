import datetime
import os

# =========================================================
# 1. EXCEPCIONES PERSONALIZADAS (Control de Errores)
# =========================================================
class EcommerceError(Exception):
    """Clase base para errores del sistema."""
    pass

class ProductoNoEncontradoError(EcommerceError):
    pass

class CantidadInvalidaError(EcommerceError):
    pass

# =========================================================
# 2. MODELOS DE DATOS (POO y Composición)
# =========================================================
class Producto:
    def __init__(self, id_prod, nombre, categoria, precio):
        self.id = id_prod
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f"[{self.id:^5}] {self.nombre:<15} | {self.categoria:<12} | ${self.precio:>8.2f}"

class Carrito:
    def __init__(self):
        self.items = [] # Composición: El carrito tiene una lista de productos

    def agregar_item(self, producto, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("⚠️ La cantidad debe ser un número positivo.")
        self.items.append({'producto': producto, 'cantidad': cantidad})

    def obtener_total(self):
        return sum(i['producto'].precio * i['cantidad'] for i in self.items)

    def mostrar_detalle(self):
        print("\n" + "="*45)
        print(f"{'RESUMEN DE TU CARRITO':^45}")
        print("="*45)
        for i in self.items:
            p = i['producto']
            subtotal = p.precio * i['cantidad']
            print(f"• {p.nombre:<15} x{i['cantidad']:>2} ... ${subtotal:>8.2f}")
        print("-" * 45)
        print(f"{'TOTAL A PAGAR:':<30} ${self.obtener_total():>8.2f}")
        print("="*45)

# =========================================================
# 3. ROLES DE USUARIO (Herencia)
# =========================================================
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Admin(Usuario):
    def mostrar_menu(self):
        print(f"\n--- 🛠️ PANEL DE CONTROL: {self.nombre} ---")
        print("1. 📋 Listar Catálogo")
        print("2. ➕ Agregar Producto")
        print("3. ❌ Eliminar Producto")
        print("4. 🚪 Cerrar Sesión")
        return input("Seleccione una opción: ")

class Cliente(Usuario):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.carrito = Carrito()

    def mostrar_menu(self):
        print(f"\n--- 🛒 BIENVENIDO/A: {self.nombre} ---")
        print("1. 📦 Ver Productos")
        print("2. 🔍 Buscar por Nombre/Categoría")
        print("3. ➕ Agregar al Carrito")
        print("4. 💳 Ver Carrito y Comprar")
        print("5. 🚪 Salir")
        return input("¿Qué deseas hacer hoy?: ")

# =========================================================
# 4. COORDINADOR DE LA TIENDA (Lógica de Archivos)
# =========================================================
class Tienda:
    def __init__(self):
        self.productos = []
        self.archivo_catalogo = "catalogo.txt"
        self.archivo_ventas = "ordenes.txt"
        self.cargar_datos()

    def cargar_datos(self):
        if os.path.exists(self.archivo_catalogo):
            with open(self.archivo_catalogo, "r", encoding="utf-8") as f:
                for linea in f:
                    id_p, nom, cat, pre = linea.strip().split(",")
                    self.productos.append(Producto(id_p, nom, cat, float(pre)))

    def guardar_datos(self):
        with open(self.archivo_catalogo, "w", encoding="utf-8") as f:
            for p in self.productos:
                f.write(f"{p.id},{p.nombre},{p.categoria},{p.precio}\n")

    def listar_catalogo(self):
        print(f"\n{'ID':^7} | {'PRODUCTO':^15} | {'CATEGORÍA':^12} | {'PRECIO':^10}")
        print("-" * 55)
        for p in self.productos:
            print(p)

    def registrar_venta(self, cliente):
        ahora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        total = cliente.carrito.obtener_total()
        with open(self.archivo_ventas, "a", encoding="utf-8") as f:
            f.write(f"[{ahora}] Cliente: {cliente.nombre} | Total: ${total:.2f}\n") 
            

# =========================================================
# 5. FLUJO PRINCIPAL
# =========================================================
def ejecutar_app():
    app = Tienda()
    
    print("✨ SISTEMA ECOMMERCE V2.0 ✨")
    rol = input("Identifíquese (ADMIN/CLIENTE): ").strip().upper()

    if rol == "ADMIN":
        user = Admin("Administrador")
        while True:
            opc = user.mostrar_menu()
            if opc == "1": app.listar_catalogo()
            elif opc == "2":
                id_p = input("ID: "); nom = input("Nombre: "); cat = input("Cat: "); pre = float(input("Precio: "))
                app.productos.append(Producto(id_p, nom, cat, pre))
                app.guardar_datos()
                print("✅ Producto guardado.")
            elif opc == "4": break

    elif rol == "CLIENTE":
        nombre_c = input("Ingresa tu nombre: ")
        user = Cliente(nombre_c)
        while True:
            opc = user.mostrar_menu()
            if opc == "1": app.listar_catalogo()
            elif opc == "3":
                id_p = input("ID del producto a comprar: ")
                try:
                    p = next((x for x in app.productos if x.id == id_p), None)
                    if not p: raise ProductoNoEncontradoError("❌ Producto no existe.")
                    cant = int(input("Cantidad: "))
                    user.carrito.agregar_item(p, cant)
                    print(f"✅ {p.nombre} añadido al carrito.")
                except EcommerceError as e: print(e)
            elif opc == "4":
                if not user.carrito.items:
                    print("⚠️ Tu carrito está vacío.")
                else:
                    user.carrito.mostrar_detalle()
                    if input("¿Confirmar compra? (s/n): ").lower() == 's':
                        app.registrar_venta(user)
                        print("🎉 ¡Gracias por tu compra! Orden registrada.")
                        break
            elif opc == "5": break

if __name__ == "__main__":
    ejecutar_app()

    print("  Para los emojins se preciona tecla Windor + Punto.😉")
    