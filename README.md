# MODA STOCK – Inventario y ventas de una tienda de ropa

Proyecto final del curso **Algoritmia y Programación** (UNIMINUTO).

**Integrantes:** Alejandro Romero, Stiven Marroquin y Gabriela Galindo.
Portal web hecho en Python con Streamlit para una empresa **ficticia**: *Confecciones Moda Viva S.A.S.*, que confecciona y vende ropa casual.

## Problemática
La tienda lleva el inventario en un cuaderno: no sabe cuántas prendas tiene por talla, se le agotan las que más se venden, no conoce la ganancia real de cada venta y no registra las devoluciones de clientes.

## Módulos
| Módulo | Qué hace |
|---|---|
| Inicio | Empresa, problemática y objetivo |
| Dashboard | 4 indicadores (valor del inventario, prendas en alerta, ventas netas, margen de ganancia), 2 gráficos interactivos y alertas de stock |
| Registros | Consultar, buscar, filtrar, crear, editar y eliminar prendas (con confirmación y código único `PRD-###`) |
| Operaciones | Registrar venta (total con descuento y ganancia), entrada de mercancía (costo promedio) y devolución de cliente |
| Reportes | Tablas filtrables, estadísticas y descarga CSV |
| Acerca de | Autores, tecnologías, uso de IA y limitaciones |

> Los datos son ficticios y se guardan en `st.session_state`: duran solo mientras la sesión está abierta, no son permanentes y no se comparten entre usuarios.

## Instalación y ejecución (Windows)
Opción fácil: doble clic en `iniciar_portal.bat` y abrir `http://localhost:8501` en el navegador.

Opción manual: en la carpeta del proyecto abre `cmd` y escribe un comando a la vez:

```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Para detener el portal, cierra la ventana negra o pulsa `Ctrl+C`.

## Pruebas manuales
| Prueba | Cómo hacerla | Resultado esperado |
|---|---|---|
| Navegación | Abrir las 6 opciones del menú | Todas cargan sin error |
| Crear | Registros > Crear: `PRD-011`, Short playero, talla M, color Azul, 20 und, mínimo 5, costo 18000, precio 45000 | Mensaje de éxito; aparece en Consultar |
| Duplicado | Crear otra vez `PRD-011` | Error "Ya existe…" |
| Dato inconsistente | Crear una prenda con precio menor que el costo | Error "Dato inconsistente…" |
| Editar | Cambiar el stock de PRD-011 a 3 | Queda en "Bajo mínimo" y aparece la alerta |
| Eliminar | Eliminar sin marcar la casilla y luego marcándola | Primero error, luego se elimina |
| Venta válida | Operaciones > Venta: PRD-001, 2 unidades, 10 % de descuento | Total $53.820 (2 × 29.900 × 0,9) y ganancia $29.820 |
| Venta inválida | PRD-001, 999 unidades | Error "Venta rechazada"; el stock no cambia |
| Devolución inconsistente | Devolver más unidades de las vendidas en una venta | Error "Operación inconsistente" |
| Indicadores | Volver al Dashboard | Los valores cambian |
| CSV | Reportes > filtrar > Descargar CSV | Archivo con los datos filtrados |

## Publicación
1. Crear un repositorio **público** en GitHub y subir `app.py`, `requirements.txt`, `README.md` y `.gitignore` (no subir `.venv`, `__pycache__` ni `iniciar_portal.bat`).
2. En https://share.streamlit.io/ elegir **Create app**, indicar el repositorio, la rama `main` y el archivo `app.py`, y pulsar **Deploy**.

## Tecnologías
Python, Streamlit, Pandas y Plotly. Código desarrollado con asistencia de Claude (Anthropic), con autorización del docente, y revisado por el grupo.
