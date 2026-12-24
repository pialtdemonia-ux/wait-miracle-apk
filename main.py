from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label


class DarkChristmasRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=32, **kwargs)
        Window.clearcolor = (0.05, 0.03, 0.04, 1)

        title = Label(
            text="ждите чудо\n🕯️  🖤  ❄️",
            halign="center",
            valign="middle",
            font_size="34sp",
            color=(0.86, 0.78, 0.76, 1),
        )
        title.bind(size=self._sync_text_size)

        subtitle = Label(
            text="сочельник в дыму · 🌲  🥀",
            halign="center",
            valign="middle",
            font_size="15sp",
            color=(0.56, 0.24, 0.27, 1),
            size_hint_y=None,
            height=48,
        )
        subtitle.bind(size=self._sync_text_size)

        self.add_widget(title)
        self.add_widget(subtitle)

    @staticmethod
    def _sync_text_size(instance, value):
        instance.text_size = value


class WaitMiracleApp(App):
    def build(self):
        self.title = "Wait Miracle"
        return DarkChristmasRoot()


if __name__ == "__main__":
    WaitMiracleApp().run()
