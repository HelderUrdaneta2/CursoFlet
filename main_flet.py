# main_flet.py
# Instalación: pip install flet
# Ejecución: python main_flet.py

import flet as ft

# --- Datos del Curso basados en la estructura del libro ---
curso_secciones = [
    {"titulo": "📘 Fundamentos", "contenido": "Variables, tipos, condicionales, bucles. El 20% de Python que resuelve el 80% de los problemas."},
    {"titulo": "🚀 Avanzados", "contenido": "Funciones, clases, decoradores, generadores. Conceptos potentes pero útiles."},
    {"titulo": "✅ Testing & Errores", "contenido": "Manejo de excepciones, tests unitarios. Código robusto y fiable."},
    {"titulo": "🐍 Pythonic", "contenido": "List comprehensions, slicing, context managers. Escribe código elegante y eficiente."},
    {"titulo": "📊 Data Science", "contenido": "Introducción a NumPy y Pandas. Análisis de datos como un experto."},
]

def main(page: ft.Page):
    page.title = "El Libro De Python - Aprende Haciendo"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK  

    # --- Controladores de Eventos ---
    def verificar_login(e):
        usuario = usuario_input.value.strip()  # Evitar espacios en blanco
        contrasena = contrasena_input.value
        
        if usuario == "admin" and contrasena == "admin123":
            page.vertical_alignment = ft.MainAxisAlignment.START
            page.clean()
            mostrar_pantalla_curso()
        else:
            snackbar = ft.SnackBar(
                ft.Text("❌ Usuario o contraseña incorrectos"),
                show_close_icon=True
            )
            page.overlay.append(snackbar)
            snackbar.open = True
            page.update()

    def lanzar_ejercicio(titulo_seccion):
        snackbar = ft.SnackBar(
            ft.Text(f"💻 ¡Abre tu editor! Practica: {titulo_seccion}"),
            show_close_icon=True
        )
        page.overlay.append(snackbar)
        snackbar.open = True
        page.update()

    def reiniciar_login(e):
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        page.clean()
        usuario_input.value = ""
        contrasena_input.value = ""
        page.add(login_view)
        page.update()

    # --- Componentes de la Pantalla de Login ---
    usuario_input = ft.TextField(
        label="Usuario", 
        width=300, 
        prefix_icon=ft.Icons.PERSON,  
        value="admin"
    )
    contrasena_input = ft.TextField(
        label="Contraseña",
        password=True, 
        can_reveal_password=True, 
        width=300, 
        prefix_icon=ft.Icons.LOCK,    
        value="admin123"
    )
    
    # ElevatedButton con Row para mejor control
    login_btn = ft.ElevatedButton(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.LOGIN),
                ft.Text("Ingresar", weight=ft.FontWeight.BOLD)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            tight=True
        ),
        on_click=verificar_login,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
        width=160
    )

    login_view = ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Icon(ft.Icons.TERMINAL, size=50, color=ft.Colors.BLUE_400), 
                    ft.Text("🔐 Acceso al Curso", size=24, weight=ft.FontWeight.BOLD),
                    ft.Container(height=10),
                    usuario_input,
                    contrasena_input,
                    ft.Container(height=10),
                    login_btn
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15,
            ),
            padding=30,
        ),
        elevation=4
    )

    # --- Pantalla del Curso ---
    def mostrar_pantalla_curso():
        lista_expansion_tiles = []
        
        for sec in curso_secciones:
            lista_expansion_tiles.append(
                ft.ExpansionTile(
                    title=ft.Text(sec["titulo"], size=18, weight=ft.FontWeight.W_500),
                    subtitle=ft.Text("Ver lecciones y ejemplos", size=13, color=ft.Colors.SURFACE_VARIANT),
                    affinity=ft.TileAffinity.PLATFORM,
                    controls=[
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text(sec["contenido"], selectable=True, size=15),
                                    ft.FilledButton(
                                        content=ft.Row(
                                            [
                                                ft.Icon(ft.Icons.CODE, size=18),
                                                ft.Text("Ejercicio práctico")
                                            ],
                                            tight=True
                                        ),
                                        on_click=lambda e, t=sec["titulo"]: lanzar_ejercicio(t)
                                    ), 
                                ],
                                spacing=10,
                            ),
                            padding=ft.padding.all(15),
                        )
                    ],
                )
            )

        # Contenedor principal de la interfaz del curso
        contenido_curso = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Column([
                                ft.Text("🐍 El Libro De Python", size=28, weight=ft.FontWeight.BOLD),
                                ft.Text("Dominar Python con ejemplos prácticos", size=14, italic=True, color=ft.Colors.BLUE_200),
                            ]),
                            ft.IconButton(
                                ft.Icons.LOGOUT, 
                                tooltip="Cerrar Sesión", 
                                on_click=reiniciar_login
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Divider(height=20),
                    
                    # Las lecciones se despliegan en esta columna
                    ft.Column(controls=lista_expansion_tiles, spacing=10),
                    
                    ft.Divider(height=30),
                    ft.Text("💡 Enfoque del Libro:", size=16, weight=ft.FontWeight.BOLD),
                    ft.Text("• Principio de Pareto: Enfócate en el 20% del lenguaje que da el 80% de resultados.", size=14),
                    ft.Text("• Aprender haciendo: Ejemplos y ejercicios prácticos desde el primer día.", size=14),
                    ft.Container(height=10),
                ],
                spacing=10,
                scroll=ft.ScrollMode.AUTO,
            ),
            padding=20,
        )

        # ResponsiveRow para adaptar a diferentes tamaños de pantalla
        curso_adaptativo = ft.ResponsiveRow(
            controls=[
                ft.Container(
                    content=contenido_curso,
                    col={"xs": 12, "md": 10, "lg": 8}
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER 
        )
        
        page.add(curso_adaptativo)
        page.update()
    
    # Carga inicial
    page.add(login_view)

if __name__ == "__main__":
    ft.app(target=main)
