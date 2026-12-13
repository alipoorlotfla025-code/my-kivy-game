
from kivy.app import App
from kivy.uix.label import Label

class MyGame(App):
    def build(self):
        return Label(text="Hello! My First Game")

MyGame().run()
