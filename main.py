from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.progressbar import ProgressBar
from kivy.clock import Clock
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp

Window.clearcolor = (0.02, 0.02, 0.02, 1)

class CyberGuard(App):

    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(20)
        )

        titre = Label(
            text="[b]CYBER GUARD AI[/b]",
            markup=True,
            font_size="28sp",
            color=(0, 1, 0.3, 1),
            size_hint_y=0.2
        )

        self.layout.add_widget(titre)

        sous_titre = Label(
            text="CENTRE DE CYBERSECURITE",
            color=(0, 1, 0.3, 1),
            font_size="15sp",
            size_hint_y=0.1
        )

        self.layout.add_widget(sous_titre)

        self.status = Label(
            text="SYSTEME PRET",
            color=(0, 1, 0, 1),
            font_size="18sp"
        )

        self.layout.add_widget(self.status)

        self.barre = ProgressBar(
            max=100,
            value=0,
            size_hint_y=0.15
        )

        self.layout.add_widget(self.barre)

        bouton = Button(
            text="LANCER UNE ANALYSE",
            background_normal="",
            background_color=(0, 0.5, 0.1, 1),
            size_hint_y=0.15
        )

        bouton.bind(on_press=self.analyser)
        self.layout.add_widget(bouton)

        rapport = Button(
            text="RAPPORT DE SECURITE",
            background_normal="",
            background_color=(0, 0.3, 0.5, 1),
            size_hint_y=0.15
        )

        rapport.bind(on_press=self.rapport)
        self.layout.add_widget(rapport)

        apropos = Button(
            text="A PROPOS",
            background_normal="",
            background_color=(0.2, 0.2, 0.2, 1),
            size_hint_y=0.12
        )

        apropos.bind(on_press=self.apropos)
        self.layout.add_widget(apropos)

        return self.layout

    def analyser(self, instance):
        self.barre.value = 0
        self.status.text = "ANALYSE DE DEMONSTRATION..."
        self.status.color = (0, 1, 0, 1)
        Clock.schedule_interval(self.progression, 0.1)

    def progression(self, dt):
        self.barre.value += 5

        if self.barre.value >= 100:
            self.status.text = "SIMULATION TERMINEE"
            return False

    def rapport(self, instance):
        contenu = Label(
            text="CYBER GUARD AI\n\n"
                 "Rapport de demonstration\n"
                 "Fichiers examines : aucun\n"
                 "Menaces detectees : non evaluees\n\n"
                 "Simulation sans danger."
        )

        Popup(
            title="RAPPORT DE SECURITE",
            content=contenu,
            size_hint=(0.85, 0.55)
        ).open()

    def apropos(self, instance):
        Popup(
            title="A PROPOS",
            content=Label(
                text="CYBER GUARD AI\n\n"
                     "Projet educatif de cybersecurite."
            ),
            size_hint=(0.8, 0.4)
        ).open()


CyberGuard().run()
