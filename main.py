import kivy

# Importa las clases necesarias de Kivy
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout


# Creamos la primera pantalla.
class MainScreen(Screen):
    def __init__(self, **kwargs):
        super(MainScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')

        # Etiqueta de la pantalla principal.
        label = Label(text="¡Bienvenido a la Pantalla Principal!")
        layout.add_widget(label)

        # Botón para ir a la segunda pantalla.
        btn = Button(text="Ir a la Segunda Pantalla")
        btn.bind(on_release=self.go_to_second_screen)
        layout.add_widget(btn)

        self.add_widget(layout)

    def go_to_second_screen(self, instance):
        self.manager.current = 'second_screen'


# Creamos la segunda pantalla.
class SecondScreen(Screen):
    def __init__(self, **kwargs):
        super(SecondScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')

        # Etiqueta de la segunda pantalla.
        label = Label(text="¡Estás en la Segunda Pantalla!")
        layout.add_widget(label)

        # Botón para regresar a la pantalla principal.
        btn = Button(text="Regresar")
        btn.bind(on_release=self.go_to_main_screen)
        layout.add_widget(btn)

        self.add_widget(layout)

    def go_to_main_screen(self, instance):
        self.manager.current = 'main_screen'


# La clase principal de la aplicación.
class ScreenApp(App):
    def build(self):
        sm = ScreenManager()

        # Agregamos ambas pantallas al ScreenManager.
        sm.add_widget(MainScreen(name='main_screen'))
        sm.add_widget(SecondScreen(name='second_screen'))

        return sm


if __name__ == '__main__':
    ScreenApp().run()
