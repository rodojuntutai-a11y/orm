from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, or_
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Definición del modelo e inicialización de la base de datos
Base = declarative_base()

class Producto(Base):
    __tablename__ = 'productos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String)
    categoria = Column(String)
    precio = Column(Float)
    stock = Column(Integer)
    activo = Column(Boolean, default=True)

engine = create_engine('sqlite:///base_de_datos.db')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# 2. Inserción de 10 productos
productos_iniciales = [
    Producto(nombre="Teclado mecanico", categoria="perifericos", precio=8500.0, stock=15),
    Producto(nombre="Mouse inalambrico", categoria="perifericos", precio=4200.0, stock=30),
    Producto(nombre="Monitor 24 pulgadas", categoria="monitores", precio=62000.0, stock=8),
    Producto(nombre="Auriculares bluetooth", categoria="audio", precio=12300.0, stock=20),
    Producto(nombre="Webcam Full HD", categoria="perifericos", precio=9800.0, stock=12),
    Producto(nombre="SSD 1TB", categoria="almacenamiento", precio=18500.0, stock=25),
    Producto(nombre="RAM 16GB", categoria="componentes", precio=15600.0, stock=18),
    Producto(nombre="Mousepad XL", categoria="perifericos", precio=2100.0, stock=40),
    Producto(nombre="Hub USB-C", categoria="accesorios", precio=5400.0, stock=6, activo=False),
    Producto(nombre="Cable HDMI", categoria="accesorios", precio=1800.0, stock=50),
]

session.add_all(productos_iniciales)
session.commit()

print(f"Total de productos insertados: {session.query(Producto).count()}") # 10

# 3. Categoría "perifericos"
print("\n--- Ejercicio 3 ---")
perifericos = session.query(Producto).filter(Producto.categoria == "perifericos").all()
for p in perifericos:
    print(f"Nombre: {p.nombre} | Precio: ${p.precio}")

# 4. Precio > $10000 de mayor a menor
print("\n--- Ejercicio 4 ---")
caros = session.query(Producto).filter(Producto.precio > 10000).order_by(Producto.precio.desc()).all()
for p in caros:
    print(f"{p.nombre}: ${p.precio}")

# 5. Stock <= 12 y activos
print("\n--- Ejercicio 5 ---")
poco_stock = session.query(Producto).filter(Producto.stock <= 12, Producto.activo == True).all()
for p in poco_stock:
    print(f"{p.nombre} (Stock: {p.stock})")

# Respuesta Ejercicio 5: No aparece el Hub USB-C porque su columna `activo` es `False`, y el filtro exige que sea `True`.

# 6. Precio entre $5000 y $20000
print("\n--- Ejercicio 6 ---")
rango_precio = session.query(Producto).filter(Producto.precio >= 5000).filter(Producto.precio <= 20000).all()
for p in rango_precio:
    print(f"{p.nombre}: ${p.precio}")

# 7. Producto más caro
mas_caro = session.query(Producto).order_by(Producto.precio.desc()).first()
print(f"\n--- Ejercicio 7 ---\nEl más caro es: {mas_caro.nombre} (${mas_caro.precio})")

# 8. Productos inactivos
print("\n--- Ejercicio 8 ---")
inactivos = session.query(Producto).filter(Producto.activo == False).all()
for p in inactivos:
    print(p.nombre)

# 9. Categoría "audio" o "componentes"
print("\n--- Ejercicio 9 ---")
audio_o_comp = session.query(Producto).filter(or_(Producto.categoria == "audio", Producto.categoria == "componentes")).all()
for p in audio_o_comp:
    print(f"{p.nombre} ({p.categoria})")

# 10. Nombre contenga la letra "a" (minúscula)
con_a = session.query(Producto).filter(Producto.nombre.contains("a")).all()
print(f"\n--- Ejercicio 10 ---\nCantidad que contienen 'a': {len(con_a)}")

# 11. Nombre empiece con "M"
empiezan_m = session.query(Producto).filter(Producto.nombre.startswith("M")).all()
print("\n--- Ejercicio 11 ---")
for p in empiezan_m:
    print(p.nombre)

# 12. Producto sin categoría y sin precio
nuevo_nulo = Producto(nombre="Adaptador genérico", categoria=None, precio=None, stock=5)
session.add(nuevo_nulo)
session.commit()

nulos_cat = session.query(Producto).filter(Producto.categoria == None).all()
print(f"\n--- Ejercicio 12 ---\nSin categoría: {[p.nombre for p in nulos_cat]}")

# Respuesta Ejercicio 12: Sí, si se filtra por `precio == None` aparece el mismo producto ("Adaptador genérico"), ya que se le asignó `None` a ambos campos.

# 13. Actualizar Hub USB-C por id
hub = session.get(Producto, 9)
if hub:
    hub.stock = 20
    hub.activo = True
    session.commit()

hub_verificado = session.get(Producto, 9)
print(f"\n--- Ejercicio 13 ---\nHub USB-C actualizado: Stock={hub_verificado.stock}, Activo={hub_verificado.activo}")

# 14. Aumento del 10% en "perifericos"
perifericos_aumento = session.query(Producto).filter(Producto.categoria == "perifericos").all()
for p in perifericos_aumento:
    p.precio = p.precio * 1.10
session.commit()

teclado = session.query(Producto).filter(Producto.nombre == "Teclado mecanico").first()
print(f"\n--- Ejercicio 14 ---\nTeclado mecánico tras el 10% de aumento: ${teclado.precio:.2f}")

# 15. Eliminar Cable HDMI por id
cable = session.get(Producto, 10)
if cable:
    session.delete(cable)
    session.commit()

print(f"\n--- Ejercicio 15 ---\nTotal tras borrar Cable HDMI: {session.query(Producto).count()}") # 10 (11 menos 1)

# 16. Eliminar productos con precio < $2000 o inactivos
a_eliminar = session.query(Producto).filter(or_(Producto.precio < 2000, Producto.activo == False)).all()
cantidad_borrados = len(a_eliminar)
for p in a_eliminar:
    session.delete(p)
session.commit()

print(f"\n--- Ejercicio 16 ---\nSe borraron {cantidad_borrados} productos.")

# --- SI TERMINARON ---

# Contenga la palabra "USB"
con_usb = session.query(Producto).filter(Producto.nombre.contains("USB")).all()
print(f"\n--- Extra 1: Contienen 'USB' ---\n{[p.nombre for p in con_usb]}")

# Ordenados por categoría y por precio ascendente
por_cat_y_precio = session.query(Producto).order_by(Producto.categoria, Producto.precio.asc()).all()
print("\n--- Extra 2: Ordenados por Categoría y Precio ---")
for p in por_cat_y_precio:
    print(f"[{p.categoria}] {p.nombre}: ${p.precio}")

# Cantidad de activos e inactivos en queries separadas
activos_count = session.query(Producto).filter(Producto.activo == True).count()
inactivos_count = session.query(Producto).filter(Producto.activo == False).count()
print(f"\n--- Extra 3: Conteo ---")
print(f"Productos activos: {activos_count}")
print(f"Productos inactivos: {inactivos_count}")