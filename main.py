from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class AnonymousMaster(App):
    def build(self):
        Window.clearcolor = (0, 0, 0, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="[b]ANONYMOUS MASTER[/b]",
            markup=True,
            font_size=28,
            color=(0, 1, 0, 1)
        )
        layout.add_widget(title)

        info = Label(
            text="WELCOME TO THE SYSTEM",
            font_size=16,
            color=(0, 1, 0, 1)
        )
        layout.add_widget(info)

        for name in [
            "Calculator",
            "Internet Check",
            "Device Info",
            "Password Checker"
        ]:
            btn = Button(
                text=name,
                background_normal="",
                background_color=(0, 0.35, 0, 1),
                color=(0, 1, 0, 1),
                font_size=18
            )
            layout.add_widget(btn)

        return layout

AnonymousMaster().run()