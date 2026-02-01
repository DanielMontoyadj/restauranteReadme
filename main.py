import json
import sys
import os
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button
from kivy.uix.label import Label


def resource_path(relative_path):
    """Obtiene la ruta absoluta para archivos externos, compatible con PyInstaller."""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class InicioScreen(Screen):
    pass

class CategoriasScreen(Screen):
    def on_pre_enter(self):
        contenedor = self.ids.categorias_box
        contenedor.clear_widgets()

        categorias = sorted(
            set(p["categoria"] for p in self.manager.menu)
        )

        for categoria in categorias:
            btn = Button(
                text=categoria,
                size_hint_y=None,
                height=50
            )
            btn.bind(
                on_press=lambda x, c=categoria: self.ir_a_productos(c)
            )
            contenedor.add_widget(btn)

    def ir_a_productos(self, categoria):
        pantalla = self.manager.get_screen("productos")
        pantalla.mostrar_productos(categoria)
        self.manager.current = "productos"

class ProductosScreen(Screen):
    def mostrar_productos(self, categoria):
        self.ids.titulo.text = categoria
        contenedor = self.ids.productos_box
        contenedor.clear_widgets()

        for p in self.manager.menu:
            if p["categoria"] == categoria:
                texto = f"{p['nombre']} - L. {p['precio']}"
                contenedor.add_widget(
                    Label(
                        text=texto,
                        size_hint_y=None,
                        height=40
                    )
                )


class MenuApp(App):
    def build(self):
        Builder.load_file(resource_path("menu.kv"))

        with open(resource_path("menu.json"), encoding="utf-8") as f:
            menu = json.load(f)

        sm = ScreenManager()
        sm.menu = menu

        sm.add_widget(InicioScreen(name="inicio"))
        sm.add_widget(CategoriasScreen(name="categorias"))
        sm.add_widget(ProductosScreen(name="productos"))

        return sm


if __name__ == "__main__":
    MenuApp().run()
