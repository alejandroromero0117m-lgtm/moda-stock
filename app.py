# =============================================================================
# MODA STOCK - Portal de inventario y ventas de una tienda de ropa
# Empresa FICTICIA: Confecciones Moda Viva S.A.S.
# Proyecto final - Algoritmia y Programación - UNIMINUTO
# Todos los datos son ficticios y se guardan solo durante la sesión (st.session_state).
# =============================================================================

from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st

# -----------------------------------------------------------------------------
# CONSTANTES (valores fijos que usa todo el programa)
# -----------------------------------------------------------------------------
NOMBRE_PORTAL = "MODA STOCK"
NOMBRE_EMPRESA = "Confecciones Moda Viva S.A.S. (empresa ficticia)"
INTEGRANTES = ["Alejandro Romero", "Stiven Marroquin", "Gabriela Galindo"]   # Integrantes del grupo
CATEGORIAS = ["Camisetas", "Pantalones", "Chaquetas", "Vestidos", "Accesorios"]
TALLAS = ["XS", "S", "M", "L", "XL", "Única"]
ESTADOS = ["Normal", "Bajo mínimo", "Agotado"]
CANTIDAD_MAXIMA = 10000          # Máximo de unidades permitido (validación de rango)
PRECIO_MAXIMO = 5000000.0        # Máximo precio o costo permitido
DESCUENTO_MAXIMO = 50.0          # Descuento máximo permitido en una venta (%)


# -----------------------------------------------------------------------------
# DATOS DE EJEMPLO (ficticios)
# -----------------------------------------------------------------------------
def crear_prendas_ejemplo():
    """Devuelve una lista de diccionarios con 10 prendas ficticias."""
    return [
        {"codigo": "PRD-001", "prenda": "Camiseta básica algodón", "categoria": "Camisetas", "talla": "M",
         "color": "Blanco", "stock": 40, "stock_minimo": 15, "costo_unitario": 12000.0, "precio_venta": 29900.0},
        {"codigo": "PRD-002", "prenda": "Camiseta estampada", "categoria": "Camisetas", "talla": "L",
         "color": "Negro", "stock": 8, "stock_minimo": 12, "costo_unitario": 15000.0, "precio_venta": 39900.0},
        {"codigo": "PRD-003", "prenda": "Jean clásico", "categoria": "Pantalones", "talla": "M",
         "color": "Azul", "stock": 25, "stock_minimo": 10, "costo_unitario": 38000.0, "precio_venta": 89900.0},
        {"codigo": "PRD-004", "prenda": "Jogger deportivo", "categoria": "Pantalones", "talla": "S",
         "color": "Gris", "stock": 6, "stock_minimo": 10, "costo_unitario": 25000.0, "precio_venta": 59900.0},
        {"codigo": "PRD-005", "prenda": "Chaqueta de jean", "categoria": "Chaquetas", "talla": "L",
         "color": "Azul", "stock": 12, "stock_minimo": 5, "costo_unitario": 65000.0, "precio_venta": 149900.0},
        {"codigo": "PRD-006", "prenda": "Buzo con capota", "categoria": "Chaquetas", "talla": "XL",
         "color": "Verde", "stock": 0, "stock_minimo": 6, "costo_unitario": 42000.0, "precio_venta": 99900.0},
        {"codigo": "PRD-007", "prenda": "Vestido casual", "categoria": "Vestidos", "talla": "S",
         "color": "Rojo", "stock": 14, "stock_minimo": 6, "costo_unitario": 35000.0, "precio_venta": 84900.0},
        {"codigo": "PRD-008", "prenda": "Vestido de fiesta", "categoria": "Vestidos", "talla": "M",
         "color": "Negro", "stock": 4, "stock_minimo": 5, "costo_unitario": 70000.0, "precio_venta": 179900.0},
        {"codigo": "PRD-009", "prenda": "Gorra bordada", "categoria": "Accesorios", "talla": "Única",
         "color": "Beige", "stock": 30, "stock_minimo": 10, "costo_unitario": 9000.0, "precio_venta": 24900.0},
        {"codigo": "PRD-010", "prenda": "Cinturón de cuero", "categoria": "Accesorios", "talla": "Única",
         "color": "Café", "stock": 18, "stock_minimo": 8, "costo_unitario": 14000.0, "precio_venta": 34900.0},
    ]


def crear_movimientos_ejemplo():
    """Historial ficticio de movimientos. El stock de las prendas de ejemplo ya los incluye."""
    # (fecha, tipo, código, prenda, cantidad, costo unitario, precio unitario, id de venta devuelta)
    datos = [
        ("2026-11-02", "Entrada", "PRD-003", "Jean clásico", 20, 38000.0, 0.0, 0),
        ("2026-11-05", "Venta", "PRD-001", "Camiseta básica algodón", 10, 12000.0, 29900.0, 0),
        ("2026-11-08", "Venta", "PRD-003", "Jean clásico", 5, 38000.0, 89900.0, 0),
        ("2026-11-12", "Venta", "PRD-007", "Vestido casual", 4, 35000.0, 76410.0, 0),
        ("2026-11-15", "Venta", "PRD-002", "Camiseta estampada", 7, 15000.0, 39900.0, 0),
        ("2026-11-18", "Devolución", "PRD-002", "Camiseta estampada", 1, 15000.0, 39900.0, 5),
        ("2026-11-22", "Venta", "PRD-005", "Chaqueta de jean", 3, 65000.0, 149900.0, 0),
        ("2026-11-25", "Venta", "PRD-009", "Gorra bordada", 6, 9000.0, 24900.0, 0),
    ]
    movimientos = []
    for numero, (fecha, tipo, codigo, prenda, cantidad, costo, precio, id_venta) in enumerate(datos, start=1):
        movimientos.append(crear_diccionario_movimiento(numero, fecha, tipo, codigo, prenda, cantidad,
                                                        costo, precio, id_venta, "Dato de ejemplo"))
    return movimientos


def crear_diccionario_movimiento(id_movimiento, fecha, tipo, codigo, prenda, cantidad, costo, precio,
                                 id_venta, observacion):
    """Arma el diccionario de un movimiento y calcula su valor y su ganancia."""
    if tipo == "Entrada":
        valor = cantidad * costo                      # Lo que costó la mercancía recibida
        ganancia = 0.0
    elif tipo == "Venta":
        valor = cantidad * precio                     # Ingreso por la venta
        ganancia = cantidad * (precio - costo)        # Ganancia = ingreso - costo
    else:  # Devolución: resta ingreso y ganancia
        valor = -cantidad * precio
        ganancia = -cantidad * (precio - costo)
    return {"id_movimiento": id_movimiento, "fecha": fecha, "tipo": tipo, "codigo": codigo, "prenda": prenda,
            "cantidad": cantidad, "costo_unitario": costo, "precio_unitario": precio, "valor": valor,
            "ganancia": ganancia, "id_venta": id_venta, "observacion": observacion}


def inicializar_datos():
    """Carga los datos de ejemplo solo la primera vez que se abre la sesión."""
    if "prendas" not in st.session_state:
        st.session_state["prendas"] = crear_prendas_ejemplo()
    if "movimientos" not in st.session_state:
        st.session_state["movimientos"] = crear_movimientos_ejemplo()


# -----------------------------------------------------------------------------
# FUNCIONES DE CÁLCULO
# -----------------------------------------------------------------------------
def calcular_estado(stock, stock_minimo):
    """Condicional principal: clasifica la prenda según sus unidades disponibles."""
    if stock <= 0:
        return "Agotado"
    elif stock < stock_minimo:
        return "Bajo mínimo"
    else:
        return "Normal"


def calcular_porcentaje(parte, total):
    """Porcentaje protegido contra división por cero."""
    if total == 0:
        return 0.0
    return parte / total * 100


def buscar_prenda(codigo):
    """Devuelve el diccionario de la prenda con ese código, o None si no existe."""
    for prenda in st.session_state["prendas"]:
        if prenda["codigo"] == codigo:
            return prenda
    return None


def obtener_tabla_prendas():
    """Convierte la lista de prendas en una tabla de Pandas con columnas calculadas."""
    columnas = ["codigo", "prenda", "categoria", "talla", "color", "stock", "stock_minimo",
                "costo_unitario", "precio_venta", "margen", "valor_inventario", "estado"]
    if len(st.session_state["prendas"]) == 0:      # Caso de lista vacía
        return pd.DataFrame(columns=columnas)
    tabla = pd.DataFrame(st.session_state["prendas"])
    tabla["valor_inventario"] = tabla["stock"] * tabla["costo_unitario"]
    tabla["margen"] = [round(calcular_porcentaje(p - c, p), 1)
                       for p, c in zip(tabla["precio_venta"], tabla["costo_unitario"])]
    tabla["estado"] = [calcular_estado(s, m) for s, m in zip(tabla["stock"], tabla["stock_minimo"])]
    return tabla[columnas]


def obtener_tabla_movimientos():
    columnas = ["id_movimiento", "fecha", "tipo", "codigo", "prenda", "cantidad", "costo_unitario",
                "precio_unitario", "valor", "ganancia", "id_venta", "observacion"]
    if len(st.session_state["movimientos"]) == 0:
        return pd.DataFrame(columns=columnas)
    return pd.DataFrame(st.session_state["movimientos"])[columnas]


def calcular_indicadores():
    """Calcula los 4 indicadores del Dashboard a partir de los datos de la sesión."""
    tabla = obtener_tabla_prendas()
    movimientos = obtener_tabla_movimientos()

    total_prendas = len(tabla)
    valor_inventario = float(tabla["valor_inventario"].sum()) if total_prendas > 0 else 0.0
    prendas_en_alerta = int((tabla["estado"] != "Normal").sum()) if total_prendas > 0 else 0

    # Ventas netas = ventas - devoluciones (las devoluciones tienen valor negativo)
    if len(movimientos) > 0:
        ventas_y_devoluciones = movimientos[movimientos["tipo"].isin(["Venta", "Devolución"])]
        ventas_netas = float(ventas_y_devoluciones["valor"].sum())
        ganancia_neta = float(ventas_y_devoluciones["ganancia"].sum())
        unidades_vendidas = int(ventas_y_devoluciones.apply(
            lambda f: f["cantidad"] if f["tipo"] == "Venta" else -f["cantidad"], axis=1).sum()) \
            if len(ventas_y_devoluciones) > 0 else 0
    else:
        ventas_netas = 0.0
        ganancia_neta = 0.0
        unidades_vendidas = 0

    return {
        "total_prendas": total_prendas,
        "valor_inventario": valor_inventario,
        "prendas_en_alerta": prendas_en_alerta,
        "porcentaje_alerta": calcular_porcentaje(prendas_en_alerta, total_prendas),
        "ventas_netas": ventas_netas,
        "unidades_vendidas": unidades_vendidas,
        "ganancia_neta": ganancia_neta,
        "margen_ganancia": calcular_porcentaje(ganancia_neta, ventas_netas),
    }


def formato_pesos(valor):
    """Formatea un número como pesos colombianos: $1.234.567"""
    signo = "-" if valor < 0 else ""
    return signo + "$" + f"{abs(valor):,.0f}".replace(",", ".")


# -----------------------------------------------------------------------------
# VALIDACIÓN Y REGISTROS (crear, editar, eliminar)
# Cada función devuelve (exito: bool, mensaje: str). Si hay error NO se modifican los datos.
# -----------------------------------------------------------------------------
def validar_prenda(datos, codigo_original=None):
    """Revisa los campos de una prenda. Devuelve una lista de errores (vacía si todo está bien)."""
    errores = []
    if datos["codigo"].strip() == "":
        errores.append("El código es obligatorio.")
    elif not datos["codigo"].startswith("PRD-"):
        errores.append("El código debe empezar por 'PRD-' (ejemplo: PRD-011).")
    # Identificador duplicado: se revisa si es nuevo o si cambió el código
    if datos["codigo"] != codigo_original and buscar_prenda(datos["codigo"]) is not None:
        errores.append(f"Ya existe una prenda con el código {datos['codigo']}.")
    if datos["prenda"].strip() == "":
        errores.append("El nombre de la prenda es obligatorio.")
    if datos["color"].strip() == "":
        errores.append("El color es obligatorio.")
    if datos["categoria"] not in CATEGORIAS:
        errores.append("Categoría no válida.")
    if datos["talla"] not in TALLAS:
        errores.append("Talla no válida.")
    if datos["stock"] < 0 or datos["stock"] > CANTIDAD_MAXIMA:
        errores.append(f"El stock debe estar entre 0 y {CANTIDAD_MAXIMA}.")
    if datos["stock_minimo"] < 0 or datos["stock_minimo"] > CANTIDAD_MAXIMA:
        errores.append(f"El stock mínimo debe estar entre 0 y {CANTIDAD_MAXIMA}.")
    if datos["costo_unitario"] <= 0 or datos["costo_unitario"] > PRECIO_MAXIMO:
        errores.append("El costo unitario debe ser mayor que 0.")
    if datos["precio_venta"] <= 0 or datos["precio_venta"] > PRECIO_MAXIMO:
        errores.append("El precio de venta debe ser mayor que 0.")
    elif datos["precio_venta"] <= datos["costo_unitario"]:
        errores.append("Dato inconsistente: el precio de venta debe ser mayor que el costo.")
    return errores


def crear_prenda(datos):
    datos["codigo"] = datos["codigo"].strip().upper()
    errores = validar_prenda(datos)
    if len(errores) > 0:
        return False, " ".join(errores)
    st.session_state["prendas"].append(datos)
    return True, f"Prenda {datos['codigo']} creada correctamente."


def editar_prenda(codigo, datos_nuevos):
    prenda = buscar_prenda(codigo)
    if prenda is None:
        return False, "La prenda no existe."
    datos_nuevos["codigo"] = codigo    # El código (identificador único) no se cambia al editar
    errores = validar_prenda(datos_nuevos, codigo_original=codigo)
    if len(errores) > 0:
        return False, " ".join(errores)
    prenda.update(datos_nuevos)
    return True, f"Prenda {codigo} actualizada."


def eliminar_prenda(codigo, confirmado):
    if not confirmado:
        return False, "Debes marcar la casilla de confirmación para eliminar."
    prenda = buscar_prenda(codigo)
    if prenda is None:
        return False, "La prenda no existe."
    st.session_state["prendas"].remove(prenda)
    return True, f"Prenda {codigo} eliminada."


# -----------------------------------------------------------------------------
# OPERACIONES DEL NEGOCIO
# -----------------------------------------------------------------------------
def guardar_movimiento(tipo, prenda, cantidad, costo, precio, id_venta, observacion):
    """Agrega un movimiento al historial con un id único consecutivo y lo devuelve."""
    movimientos = st.session_state["movimientos"]
    nuevo_id = max([m["id_movimiento"] for m in movimientos], default=0) + 1
    movimiento = crear_diccionario_movimiento(nuevo_id, date.today().isoformat(), tipo, prenda["codigo"],
                                              prenda["prenda"], cantidad, costo, precio, id_venta, observacion)
    movimientos.append(movimiento)
    return movimiento


def registrar_entrada(codigo, cantidad, costo_compra, observacion=""):
    """Operación 1: llegan prendas de taller o proveedor. Suma stock y recalcula el costo promedio."""
    prenda = buscar_prenda(codigo)
    if prenda is None:
        return False, "Selecciona una prenda existente."
    if cantidad <= 0 or cantidad > CANTIDAD_MAXIMA:
        return False, f"La cantidad debe estar entre 1 y {CANTIDAD_MAXIMA} unidades."
    if costo_compra <= 0 or costo_compra > PRECIO_MAXIMO:
        return False, "El costo unitario de la compra debe ser mayor que 0."

    stock_anterior = prenda["stock"]
    nuevo_stock = stock_anterior + cantidad
    # Costo promedio ponderado = (valor anterior + valor recibido) / unidades totales.
    # nuevo_stock siempre es mayor que 0 porque cantidad > 0: no hay división por cero.
    nuevo_costo = (stock_anterior * prenda["costo_unitario"] + cantidad * costo_compra) / nuevo_stock

    prenda["stock"] = nuevo_stock
    prenda["costo_unitario"] = round(nuevo_costo, 2)
    guardar_movimiento("Entrada", prenda, cantidad, costo_compra, 0.0, 0, observacion)
    mensaje = (f"Entrada registrada: {cantidad} unidades de {prenda['prenda']}. Nuevo stock: {nuevo_stock}. "
               f"Nuevo costo promedio: {formato_pesos(nuevo_costo)}.")
    if prenda["costo_unitario"] >= prenda["precio_venta"]:
        mensaje += " Atención: el costo ya supera el precio de venta; revisa el precio."
    return True, mensaje


def registrar_venta(codigo, cantidad, descuento, observacion=""):
    """Operación 2: venta a un cliente. Calcula total y ganancia; no permite vender más de lo que hay."""
    prenda = buscar_prenda(codigo)
    if prenda is None:
        return False, "Selecciona una prenda existente."
    if cantidad <= 0:
        return False, "La cantidad vendida debe ser mayor que 0."
    if descuento < 0 or descuento > DESCUENTO_MAXIMO:
        return False, f"El descuento debe estar entre 0 % y {DESCUENTO_MAXIMO:.0f} %."
    if cantidad > prenda["stock"]:
        return False, (f"Venta rechazada: solo hay {prenda['stock']} unidades de {prenda['prenda']} y se "
                       f"intentaron vender {cantidad}. El inventario no se modificó.")

    # Cálculo del precio con descuento: precio × (1 - descuento / 100)
    precio_final = round(prenda["precio_venta"] * (1 - descuento / 100), 2)
    if precio_final <= prenda["costo_unitario"]:
        return False, (f"Venta rechazada: con {descuento:.0f} % de descuento el precio "
                       f"({formato_pesos(precio_final)}) queda por debajo del costo "
                       f"({formato_pesos(prenda['costo_unitario'])}). Habría pérdida.")

    prenda["stock"] = prenda["stock"] - cantidad
    movimiento = guardar_movimiento("Venta", prenda, cantidad, prenda["costo_unitario"], precio_final, 0,
                                    observacion)
    mensaje = (f"Venta N.º {movimiento['id_movimiento']} registrada: {cantidad} × {formato_pesos(precio_final)} "
               f"= {formato_pesos(movimiento['valor'])}. Ganancia: {formato_pesos(movimiento['ganancia'])}. "
               f"Quedan {prenda['stock']} unidades.")
    if calcular_estado(prenda["stock"], prenda["stock_minimo"]) != "Normal":
        mensaje += " Atención: la prenda quedó por debajo del stock mínimo."
    return True, mensaje


def unidades_disponibles_para_devolver(id_venta):
    """Unidades de una venta que todavía se pueden devolver: vendidas - ya devueltas."""
    venta = None
    devueltas = 0
    for movimiento in st.session_state["movimientos"]:
        if movimiento["id_movimiento"] == id_venta and movimiento["tipo"] == "Venta":
            venta = movimiento
        if movimiento["tipo"] == "Devolución" and movimiento["id_venta"] == id_venta:
            devueltas += movimiento["cantidad"]
    if venta is None:
        return None, 0
    return venta, venta["cantidad"] - devueltas


def registrar_devolucion(id_venta, cantidad, observacion=""):
    """Operación 3: un cliente devuelve prendas de una venta. Regresan al inventario."""
    venta, disponibles = unidades_disponibles_para_devolver(id_venta)
    if venta is None:
        return False, f"No existe una venta con el número {id_venta}."
    if cantidad <= 0:
        return False, "La cantidad devuelta debe ser mayor que 0."
    if cantidad > disponibles:
        return False, (f"Operación inconsistente: de la venta N.º {id_venta} solo se pueden devolver "
                       f"{disponibles} unidades. No se modificó nada.")
    prenda = buscar_prenda(venta["codigo"])
    if prenda is None:
        return False, "La prenda de esa venta ya no existe en el inventario."

    prenda["stock"] = prenda["stock"] + cantidad
    guardar_movimiento("Devolución", prenda, cantidad, venta["costo_unitario"], venta["precio_unitario"],
                       id_venta, observacion)
    return True, (f"Devolución registrada: {cantidad} unidades de {prenda['prenda']} (venta N.º {id_venta}). "
                  f"Se descuentan {formato_pesos(cantidad * venta['precio_unitario'])} de las ventas. "
                  f"Stock: {prenda['stock']}.")


# -----------------------------------------------------------------------------
# AYUDAS DE INTERFAZ
# -----------------------------------------------------------------------------
def guardar_aviso(exito, mensaje):
    """Guarda un mensaje para mostrarlo después de recargar la página."""
    st.session_state["aviso"] = (exito, mensaje)


def mostrar_aviso():
    if "aviso" in st.session_state:
        exito, mensaje = st.session_state.pop("aviso")
        if exito:
            st.success(mensaje)
        else:
            st.error(mensaje)


def tabla_para_mostrar(tabla):
    """Renombra columnas a español claro para mostrarlas al usuario."""
    return tabla.rename(columns={
        "codigo": "Código", "prenda": "Prenda", "categoria": "Categoría", "talla": "Talla", "color": "Color",
        "stock": "Stock", "stock_minimo": "Stock mínimo", "costo_unitario": "Costo unitario",
        "precio_venta": "Precio de venta", "margen": "Margen %", "valor_inventario": "Valor inventario",
        "estado": "Estado", "id_movimiento": "N.º", "fecha": "Fecha", "tipo": "Tipo", "cantidad": "Cantidad",
        "precio_unitario": "Precio unitario", "valor": "Valor", "ganancia": "Ganancia",
        "id_venta": "Venta devuelta", "observacion": "Observación",
    })


def opciones_prendas():
    """Lista de textos 'código - prenda (talla)' para los selectores."""
    return [f"{p['codigo']} - {p['prenda']} ({p['talla']})" for p in st.session_state["prendas"]]


def codigo_desde_opcion(opcion):
    return opcion.split(" - ")[0]


def aplicar_estilos():
    st.markdown("""
        <style>
        [data-testid="stSidebar"] {background-color: #4A148C;}
        [data-testid="stSidebar"] * {color: #FFFFFF;}
        [data-testid="stMetric"] {background-color: rgba(156, 39, 176, 0.10);
                                  border: 1px solid rgba(156, 39, 176, 0.35);
                                  border-radius: 10px; padding: 10px;}
        </style>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# PÁGINAS (MÓDULOS)
# -----------------------------------------------------------------------------
def pagina_inicio():
    st.title(f"👕 {NOMBRE_PORTAL}")
    st.subheader(NOMBRE_EMPRESA)
    st.write("Empresa ficticia que confecciona y vende ropa casual en su tienda: camisetas, pantalones, "
             "chaquetas, vestidos y accesorios.")
    columna1, columna2 = st.columns(2)
    with columna1:
        st.markdown("### ❗ Problemática")
        st.write("La tienda lleva el inventario en un cuaderno. No sabe con certeza cuántas prendas tiene por "
                 "talla, se le agotan las que más se venden, no conoce la ganancia real de cada venta y las "
                 "devoluciones de clientes no se registran.")
    with columna2:
        st.markdown("### 🎯 Objetivo")
        st.write("Registrar en un solo portal las prendas, las entradas de mercancía, las ventas y las "
                 "devoluciones, para calcular el valor del inventario, las ventas netas, la ganancia y generar "
                 "alertas cuando una prenda está por agotarse.")
    st.info(f"Datos actuales de la sesión: {len(st.session_state['prendas'])} prendas y "
            f"{len(st.session_state['movimientos'])} movimientos registrados.")
    st.warning("Los datos son ficticios y se guardan solo mientras la sesión está abierta. "
               "No son permanentes ni se comparten entre usuarios.")


def pagina_dashboard():
    st.title("📊 Dashboard")
    indicadores = calcular_indicadores()
    tabla = obtener_tabla_prendas()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Valor del inventario", formato_pesos(indicadores["valor_inventario"]))
    c2.metric("Prendas en alerta", f"{indicadores['prendas_en_alerta']} de {indicadores['total_prendas']}",
              f"{indicadores['porcentaje_alerta']:.1f} %", delta_color="inverse")
    c3.metric("Ventas netas", formato_pesos(indicadores["ventas_netas"]),
              f"{indicadores['unidades_vendidas']} unidades", delta_color="off")
    c4.metric("Margen de ganancia", f"{indicadores['margen_ganancia']:.1f} %",
              formato_pesos(indicadores["ganancia_neta"]), delta_color="off")

    if len(tabla) == 0:
        st.info("No hay prendas registradas. Crea una en el módulo Registros para ver indicadores y gráficos.")
        return

    # Alertas generadas a partir de los datos
    st.markdown("### 🚨 Alertas")
    agotadas = tabla[tabla["estado"] == "Agotado"]
    bajas = tabla[tabla["estado"] == "Bajo mínimo"]
    for _, fila in agotadas.iterrows():
        st.error(f"AGOTADO: {fila['prenda']} talla {fila['talla']} ({fila['codigo']}). Pedir reposición.")
    for _, fila in bajas.iterrows():
        faltante = fila["stock_minimo"] - fila["stock"]
        st.warning(f"Bajo mínimo: {fila['prenda']} talla {fila['talla']} ({fila['codigo']}): "
                   f"faltan {faltante} unidades para el mínimo.")
    if len(agotadas) == 0 and len(bajas) == 0:
        st.success("Todas las prendas están por encima del stock mínimo.")

    st.markdown("### 📈 Gráficos")
    g1, g2 = st.columns(2)
    with g1:
        datos_barras = tabla.melt(id_vars=["codigo"], value_vars=["stock", "stock_minimo"],
                                  var_name="Medida", value_name="Unidades")
        datos_barras["Medida"] = datos_barras["Medida"].replace({"stock": "Stock actual",
                                                                 "stock_minimo": "Stock mínimo"})
        figura1 = px.bar(datos_barras, x="codigo", y="Unidades", color="Medida", barmode="group",
                         title="Stock actual vs. stock mínimo", labels={"codigo": "Prenda"},
                         color_discrete_sequence=["#7B1FA2", "#FF7043"])
        st.plotly_chart(figura1, key="grafico_stock")
    with g2:
        movimientos = obtener_tabla_movimientos()
        ventas = movimientos[movimientos["tipo"].isin(["Venta", "Devolución"])].copy()
        if len(ventas) == 0:
            st.info("Aún no hay ventas para graficar.")
        else:
            ventas = ventas.merge(tabla[["codigo", "categoria"]], on="codigo", how="left")
            ventas["categoria"] = ventas["categoria"].fillna("Prenda eliminada")
            ventas_categoria = ventas.groupby("categoria", as_index=False)["valor"].sum()
            ventas_categoria = ventas_categoria[ventas_categoria["valor"] > 0]
            figura2 = px.pie(ventas_categoria, names="categoria", values="valor", hole=0.4,
                             title="Ventas netas por categoría")
            st.plotly_chart(figura2, key="grafico_categorias")


def formulario_prenda(prefijo, valores, es_edicion):
    """Dibuja los campos del formulario y devuelve un diccionario con lo digitado."""
    col1, col2 = st.columns(2)
    with col1:
        codigo = st.text_input("Código (ej. PRD-011)", value=valores["codigo"], key=f"{prefijo}_codigo",
                               disabled=es_edicion)
        nombre = st.text_input("Nombre de la prenda", value=valores["prenda"], key=f"{prefijo}_prenda")
        categoria = st.selectbox("Categoría", CATEGORIAS, index=CATEGORIAS.index(valores["categoria"]),
                                 key=f"{prefijo}_categoria")
        talla = st.selectbox("Talla", TALLAS, index=TALLAS.index(valores["talla"]), key=f"{prefijo}_talla")
        color = st.text_input("Color", value=valores["color"], key=f"{prefijo}_color")
    with col2:
        stock = st.number_input("Unidades en stock", min_value=0, value=int(valores["stock"]), step=1,
                                key=f"{prefijo}_stock")
        stock_minimo = st.number_input("Stock mínimo", min_value=0, value=int(valores["stock_minimo"]), step=1,
                                       key=f"{prefijo}_minimo")
        costo = st.number_input("Costo unitario ($)", min_value=0.0, value=float(valores["costo_unitario"]),
                                step=1000.0, key=f"{prefijo}_costo")
        precio = st.number_input("Precio de venta ($)", min_value=0.0, value=float(valores["precio_venta"]),
                                 step=1000.0, key=f"{prefijo}_precio")
    return {"codigo": codigo, "prenda": nombre, "categoria": categoria, "talla": talla, "color": color,
            "stock": int(stock), "stock_minimo": int(stock_minimo), "costo_unitario": float(costo),
            "precio_venta": float(precio)}


def pagina_registros():
    st.title("🗂️ Registros de prendas")
    mostrar_aviso()
    pestana_consultar, pestana_crear, pestana_editar, pestana_eliminar = st.tabs(
        ["🔎 Consultar", "➕ Crear", "✏️ Editar", "🗑️ Eliminar"])

    with pestana_consultar:
        tabla = obtener_tabla_prendas()
        col1, col2, col3 = st.columns([2, 1, 1])
        texto = col1.text_input("Buscar por código, prenda o color", key="reg_buscar")
        categoria = col2.selectbox("Categoría", ["Todas"] + CATEGORIAS, key="reg_categoria")
        estado = col3.selectbox("Estado", ["Todos"] + ESTADOS, key="reg_estado")
        if texto.strip() != "":
            coincide = (tabla["codigo"].str.contains(texto, case=False, regex=False) |
                        tabla["prenda"].str.contains(texto, case=False, regex=False) |
                        tabla["color"].str.contains(texto, case=False, regex=False))
            tabla = tabla[coincide]
        if categoria != "Todas":
            tabla = tabla[tabla["categoria"] == categoria]
        if estado != "Todos":
            tabla = tabla[tabla["estado"] == estado]
        if len(tabla) == 0:
            st.info("No hay registros que coincidan con la búsqueda.")
        else:
            st.caption(f"{len(tabla)} registro(s) encontrados.")
            st.dataframe(tabla_para_mostrar(tabla), hide_index=True)

    with pestana_crear:
        with st.form("form_crear"):
            vacio = {"codigo": "", "prenda": "", "categoria": CATEGORIAS[0], "talla": "M", "color": "",
                     "stock": 0, "stock_minimo": 0, "costo_unitario": 0.0, "precio_venta": 0.0}
            datos = formulario_prenda("crear", vacio, es_edicion=False)
            if st.form_submit_button("Guardar prenda", type="primary"):
                exito, mensaje = crear_prenda(datos)
                if exito:
                    guardar_aviso(True, mensaje)
                    st.rerun()
                else:
                    st.error(mensaje)

    with pestana_editar:
        if len(st.session_state["prendas"]) == 0:
            st.info("No hay prendas para editar.")
        else:
            opcion = st.selectbox("Prenda a editar", opciones_prendas(), key="editar_seleccion")
            codigo = codigo_desde_opcion(opcion)
            prenda = buscar_prenda(codigo)
            with st.form("form_editar"):
                datos = formulario_prenda(f"editar_{codigo}", prenda, es_edicion=True)
                if st.form_submit_button("Guardar cambios", type="primary"):
                    exito, mensaje = editar_prenda(codigo, datos)
                    if exito:
                        guardar_aviso(True, mensaje)
                        st.rerun()
                    else:
                        st.error(mensaje)

    with pestana_eliminar:
        if len(st.session_state["prendas"]) == 0:
            st.info("No hay prendas para eliminar.")
        else:
            with st.form("form_eliminar"):
                opcion = st.selectbox("Prenda a eliminar", opciones_prendas(), key="eliminar_seleccion")
                confirmado = st.checkbox("Confirmo que deseo eliminar esta prenda", key="eliminar_confirmar")
                if st.form_submit_button("Eliminar"):
                    exito, mensaje = eliminar_prenda(codigo_desde_opcion(opcion), confirmado)
                    if exito:
                        guardar_aviso(True, mensaje)
                        st.rerun()
                    else:
                        st.error(mensaje)


def pagina_operaciones():
    st.title("⚙️ Operaciones")
    mostrar_aviso()
    if len(st.session_state["prendas"]) == 0:
        st.info("No hay prendas registradas. Crea una en Registros antes de hacer operaciones.")
        return

    pestana_venta, pestana_entrada, pestana_devolucion = st.tabs(
        ["🛒 Registrar venta", "📥 Entrada de mercancía", "↩️ Devolución de cliente"])

    with pestana_venta:
        st.caption("Calcula el total y la ganancia de la venta. No permite vender más unidades de las que hay "
                   f"ni descuentos mayores al {DESCUENTO_MAXIMO:.0f} %.")
        with st.form("form_venta"):
            opcion = st.selectbox("Prenda", opciones_prendas(), key="venta_prenda")
            cantidad = st.number_input("Unidades vendidas", min_value=0, step=1, key="venta_cantidad")
            descuento = st.number_input("Descuento (%)", min_value=0.0, max_value=100.0, step=5.0,
                                        key="venta_descuento")
            observacion = st.text_input("Observación (opcional)", key="venta_obs")
            if st.form_submit_button("Registrar venta", type="primary"):
                exito, mensaje = registrar_venta(codigo_desde_opcion(opcion), int(cantidad), descuento,
                                                 observacion)
                guardar_aviso(exito, mensaje)
                st.rerun()

    with pestana_entrada:
        st.caption("Suma las prendas recibidas del taller o proveedor y recalcula el costo promedio.")
        with st.form("form_entrada"):
            opcion = st.selectbox("Prenda", opciones_prendas(), key="entrada_prenda")
            cantidad = st.number_input("Unidades recibidas", min_value=0, step=1, key="entrada_cantidad")
            costo = st.number_input("Costo unitario de la compra ($)", min_value=0.0, step=1000.0,
                                    key="entrada_costo")
            observacion = st.text_input("Observación (opcional)", key="entrada_obs")
            if st.form_submit_button("Registrar entrada", type="primary"):
                exito, mensaje = registrar_entrada(codigo_desde_opcion(opcion), int(cantidad), costo, observacion)
                guardar_aviso(exito, mensaje)
                st.rerun()

    with pestana_devolucion:
        st.caption("El cliente devuelve prendas de una venta. Solo se puede devolver lo que se vendió.")
        ventas = [m for m in st.session_state["movimientos"] if m["tipo"] == "Venta"]
        if len(ventas) == 0:
            st.info("Aún no hay ventas registradas.")
        else:
            opciones_ventas = [f"{v['id_movimiento']} - {v['prenda']} ({v['cantidad']} und, {v['fecha']})"
                               for v in reversed(ventas)]
            with st.form("form_devolucion"):
                opcion = st.selectbox("Venta", opciones_ventas, key="devolucion_venta")
                cantidad = st.number_input("Unidades devueltas", min_value=0, step=1, key="devolucion_cantidad")
                observacion = st.text_input("Motivo (opcional)", key="devolucion_obs")
                if st.form_submit_button("Registrar devolución", type="primary"):
                    id_venta = int(opcion.split(" - ")[0])
                    exito, mensaje = registrar_devolucion(id_venta, int(cantidad), observacion)
                    guardar_aviso(exito, mensaje)
                    st.rerun()

    st.markdown("### Inventario actual")
    st.dataframe(tabla_para_mostrar(obtener_tabla_prendas()[["codigo", "prenda", "talla", "stock",
                                                             "stock_minimo", "precio_venta", "estado"]]),
                 hide_index=True)
    st.markdown("### Últimos movimientos")
    movimientos = obtener_tabla_movimientos()
    if len(movimientos) == 0:
        st.info("Aún no hay movimientos.")
    else:
        st.dataframe(tabla_para_mostrar(movimientos.sort_values("id_movimiento", ascending=False).head(10)),
                     hide_index=True)


def pagina_reportes():
    st.title("📑 Reportes")
    pestana_inventario, pestana_movimientos = st.tabs(["Inventario", "Ventas y movimientos"])

    with pestana_inventario:
        tabla = obtener_tabla_prendas()
        col1, col2 = st.columns(2)
        categorias = col1.multiselect("Categorías", CATEGORIAS, default=CATEGORIAS, key="rep_categorias")
        estados = col2.multiselect("Estados", ESTADOS, default=ESTADOS, key="rep_estados")
        filtrada = tabla[tabla["categoria"].isin(categorias) & tabla["estado"].isin(estados)]
        if len(filtrada) == 0:
            st.info("No hay datos con los filtros seleccionados.")
        else:
            e1, e2, e3, e4 = st.columns(4)
            e1.metric("Prendas", len(filtrada))
            e2.metric("Unidades", int(filtrada["stock"].sum()))
            e3.metric("Valor del inventario", formato_pesos(filtrada["valor_inventario"].sum()))
            e4.metric("Margen promedio", f"{filtrada['margen'].mean():.1f} %")
            st.dataframe(tabla_para_mostrar(filtrada), hide_index=True)
            st.download_button("⬇️ Descargar CSV de inventario",
                               data=filtrada.to_csv(index=False).encode("utf-8-sig"),
                               file_name="reporte_inventario.csv", mime="text/csv", key="descargar_inventario")

    with pestana_movimientos:
        movimientos = obtener_tabla_movimientos()
        if len(movimientos) == 0:
            st.info("Aún no hay movimientos.")
        else:
            tipos = st.multiselect("Tipo de movimiento", ["Venta", "Entrada", "Devolución"],
                                   default=["Venta", "Entrada", "Devolución"], key="rep_tipos")
            filtrados = movimientos[movimientos["tipo"].isin(tipos)]
            if len(filtrados) == 0:
                st.info("No hay movimientos con los filtros seleccionados.")
            else:
                resumen = filtrados.groupby("tipo", as_index=False).agg(
                    movimientos=("id_movimiento", "count"), unidades=("cantidad", "sum"),
                    valor_total=("valor", "sum"), ganancia=("ganancia", "sum"))
                st.dataframe(resumen.rename(columns={"tipo": "Tipo", "movimientos": "N.º movimientos",
                                                     "unidades": "Unidades", "valor_total": "Valor total",
                                                     "ganancia": "Ganancia"}), hide_index=True)
                st.dataframe(tabla_para_mostrar(filtrados), hide_index=True)
                st.download_button("⬇️ Descargar CSV de movimientos",
                                   data=filtrados.to_csv(index=False).encode("utf-8-sig"),
                                   file_name="reporte_movimientos.csv", mime="text/csv",
                                   key="descargar_movimientos")


def pagina_acerca_de():
    st.title("ℹ️ Acerca de")
    st.markdown("**Autores:** " + ", ".join(INTEGRANTES))
    st.markdown("""
**Curso:** Algoritmia y Programación – UNIMINUTO
**Proyecto:** Proyecto final – Portal web con IA

**Tecnologías:** Python, Streamlit (interfaz web), Pandas (tablas y cálculos), Plotly (gráficos interactivos),
GitHub (código fuente) y Streamlit Community Cloud (publicación).

**Asistencia de IA:** el código fue generado con ayuda de Claude (Anthropic), con autorización del docente,
y fue revisado, probado y ajustado por el grupo.

**Limitaciones:**
- Los datos son ficticios; Confecciones Moda Viva S.A.S. no existe.
- La información se guarda en `st.session_state`: se pierde al cerrar o recargar la sesión y no se comparte
  entre usuarios. No es una base de datos permanente.
- No tiene usuarios ni contraseñas; es un prototipo académico.
""")


# -----------------------------------------------------------------------------
# PROGRAMA PRINCIPAL: menú lateral y navegación
# -----------------------------------------------------------------------------
def main():
    st.set_page_config(page_title=NOMBRE_PORTAL, page_icon="👕", layout="wide")
    aplicar_estilos()
    inicializar_datos()

    paginas = {
        "Inicio": pagina_inicio,
        "Dashboard": pagina_dashboard,
        "Registros": pagina_registros,
        "Operaciones": pagina_operaciones,
        "Reportes": pagina_reportes,
        "Acerca de": pagina_acerca_de,
    }
    st.sidebar.title(f"👕 {NOMBRE_PORTAL}")
    st.sidebar.caption("Inventario y ventas de ropa")
    seleccion = st.sidebar.radio("Menú", list(paginas.keys()), key="menu_principal")
    st.sidebar.markdown("---")
    st.sidebar.caption("Datos ficticios. Se reinician al cerrar la sesión.")
    paginas[seleccion]()


if __name__ == "__main__":
    main()
