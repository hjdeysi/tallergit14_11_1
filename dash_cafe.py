# ---------------------------------------------------------
# DASHBOARD BÁSICO EN STREAMLIT – EMPRENDIMIENTO DE CAFÉ
# Autor: (tu nombre)
# Explicación: Este es un dashboard muy simple para mostrar
# información general de un emprendimiento de cafetería.
# Ideal para la primera clase.
# ---------------------------------------------------------

# Importamos Streamlit (la librería que permite crear dashboards)
import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# TÍTULO PRINCIPAL DEL DASHBOARD
# ---------------------------------------------------------
st.title("☕ Dashboard Básico – Cafetería Aroma")

# Texto introductorio
st.write("""
Bienvenido al dashboard inicial del emprendimiento **Café Aroma**.  
Aquí mostraremos información muy básica usando Streamlit: textos, tablas e incluso un gráfico.
""")

# ---------------------------------------------------------
# MOSTRAR UNA IMAGEN
# ---------------------------------------------------------
st.subheader("📷 Imagen de referencia del emprendimiento")

# Nota: Puedes reemplazar el link por una imagen tuya o local.
st.image(
    "https://images.pexels.com/photos/302899/pexels-photo-302899.jpeg",
    caption="Cafetería Aroma – Imagen ilustrativa",
    use_column_width=True
)

# ---------------------------------------------------------
# CREAR DATOS BÁSICOS DEL MENÚ
# ---------------------------------------------------------
st.subheader("📋 Menú básico de Café Aroma")

# Creamos una tabla simple con Pandas
menu = {
    "Producto": ["Café Americano", "Cappuccino", "Latte", "Brownie"],
    "Precio (S/)": [6, 9, 10, 7]
}

df_menu = pd.DataFrame(menu)

# Mostramos la tabla en Streamlit
st.table(df_menu)

# ---------------------------------------------------------
# GRÁFICO MUY SIMPLE
# ---------------------------------------------------------
st.subheader("📊 Ventas aproximadas (datos de ejemplo)")

# Datos básicos de ejemplo
ventas = {
    "Producto": ["Americano", "Cappuccino", "Latte", "Brownie"],
    "Unidades Vendidas": [30, 45, 20, 15]
}

df_ventas = pd.DataFrame(ventas)

# Hacemos un gráfico de barras con Streamlit
st.bar_chart(df_ventas.set_index("Producto"))

# ---------------------------------------------------------
# TEXTO FINAL
# ---------------------------------------------------------
st.write("""
Este dashboard es solo una demostración básica.  
En clases más avanzadas veremos cómo agregar:
- Filtros  
- Gráficos más completos  
- Bases de datos reales  
- Formularios interactivos  
- Módulos de ventas  

¡Este es el primer paso para crear dashboards profesionales!
""")
