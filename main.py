from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        layout.add_widget(Label(text='اهلا فيك بتطبيقي', font_size=30))
        btn = Button(text='كبس هون', font_size=25, size_hint=(1, 0.3))
        btn.bind(on_press=lambda x: setattr(btn, 'text', 'تم! اشتغل التطبيق'))
        layout.add_widget(btn)
        return layout

MyApp().run()
