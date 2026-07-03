¿Para qué sirve cada parte? 
1.​Producto y Catalogo: Representan la base de datos de la tienda. El Catalogo usa un archivo de texto para que los productos no se borren al apagar la PC.
2.​Usuario, Admin y Cliente: Usamos Herencia para que ambos compartan tener un nombre de usuario, pero el Admin tenga herramientas de gestión y el Cliente tenga un Carrito.
3.​try / except: Se usa para atrapar errores (como poner letras en el precio o buscar un producto que no existe) sin que el programa "explote".
​4.datetime: Se utiliza para ponerle fecha y hora exacta a las compras en el archivo ordenes.txt.


¿Por qué este código es "mejor"?
1.​Formateo de Texto: Usé f-strings con formatos como {p.nombre:<15}, lo que hace que las tablas en la consola queden perfectamente alineadas, igual que en un sistema real.
​2.Emojis y Estética: Añadí iconos simples que hacen que la interfaz sea más amigable al usuario.
​3.Robustez: Incluí encoding="utf-8" en la apertura de archivos para evitar problemas con tildes o la letra "ñ" en Windows.
​4.Lógica Avanzada: Usé una función next() con una expresión generadora para buscar productos de forma más elegante que un simple ciclo for.
​5.Modularidad: El código está dividido en bloques claros con comentarios llamativos, lo que facilita mucho explicarlo durante una exposición.