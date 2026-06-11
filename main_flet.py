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
        usuario = usuario_input.value.strip() if usuario_input.value else ""
        contrasena = contrasena_input.value if contrasena_input.value else ""
        
        if usuario == "admin" and contrasena == "admin123":
            page.vertical_alignment = ft.MainAxisAlignment.START
            page.clean()
            mostrar_pantalla_curso()
        else:
            snackbar = ft.SnackBar(
                content=ft.Text("❌ Usuario o contraseña incorrectos")
            )
            page.overlay.append(snackbar)
            snackbar.open = True
            page.update()

    def lanzar_ejercicio(titulo_seccion):
        snackbar = ft.SnackBar(
            content=ft.Text(f"💻 ¡Abre tu editor! Practica: {titulo_seccion}")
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
    
    # ElevatedButton simplificado
    login_btn = ft.ElevatedButton(
        text="Ingresar",
        on_click=verificar_login,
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
            # Crear botón de ejercicio
            ejercicio_btn = ft.FilledButton(
                text="Ejercicio práctico",
                icon=ft.Icons.CODE,
                on_click=lambda e, t=sec["titulo"]: lanzar_ejercicio(t)
            )
            
            # Crear tile de expansión
            tile = ft.ExpansionTile(
                title=ft.Text(sec["titulo"], size=18, weight=ft.FontWeight.W_500),
                subtitle=ft.Text("Ver lecciones y ejemplos", size=13),
                controls=[
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(sec["contenido"], selectable=True, size=15),
                                ejercicio_btn
                            ],
                            spacing=10,
                        ),
                        padding=15,
                    )
                ],
            )
            lista_expansion_tiles.append(tile)

        # Encabezado del curso
        header = ft.Row(
            [
                ft.Column([
                    ft.Text("🐍 El Libro De Python", size=28, weight=ft.FontWeight.BOLD),
                    ft.Text("Dominar Python con ejemplos prácticos", size=14, italic=True),
                ]),
                ft.IconButton(
                    icon=ft.Icons.LOGOUT,
                    tooltip="Cerrar Sesión", 
                    on_click=reiniciar_login
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

        # Secciones del curso
        secciones = ft.Column(
            controls=lista_expansion_tiles,
            spacing=10,
            scroll=ft.ScrollMode.AUTO
        )

        # Información del enfoque
        footer = ft.Column(
            [
                ft.Divider(height=30),
                ft.Text("💡 Enfoque del Libro:", size=16, weight=ft.FontWeight.BOLD),
                ft.Text("• Principio de Pareto: Enfócate en el 20% del lenguaje que da el 80% de resultados.", size=14),
                ft.Text("• Aprender haciendo: Ejemplos y ejercicios prácticos desde el primer día.", size=14),
            ],
            spacing=10
        )

        # Contenido principal
        main_content = ft.Column(
            [
                header,
                ft.Divider(height=20),
                secciones,
                footer,
            ],
            spacing=10,
            scroll=ft.ScrollMode.AUTO
        )

        # Contenedor envolvente
        page.add(main_content)
        page.update()
    
    # Carga inicial
    page.add(login_view)

if __name__ == "__main__":
    ft.app(target=main)
