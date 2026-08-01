from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class KlausApp(App):
    def build(self):
        self.title = "Klaus"
        
        # Ana düzen
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Başlık Etiketi
        self.header_label = Label(
            text='Klaus Asistanına Hoş Geldin', 
            font_size=24, 
            size_hint_y=None, 
            height=50
        )
        layout.add_widget(self.header_label)
        
        # Sohbet Ekranı / Çıktı Alanı
        self.chat_display = TextInput(
            text='Klaus: Merhaba! Sana nasıl yardımcı olabilirim?\n',
            readonly=True,
            multiline=True
        )
        layout.add_widget(self.chat_display)
        
        # Kullanıcı Girdi Alanı
        self.user_input = TextInput(
            text='',
            hint_text='Mesajınızı buraya yazın...',
            size_hint_y=None,
            height=50,
            multiline=False
        )
        layout.add_widget(self.user_input)
        
        # Gönder Butonu
        self.send_button = Button(
            text='Gönder',
            size_hint_y=None,
            height=50,
            background_color=(0.1, 0.5, 0.8, 1)
        )
        self.send_button.bind(on_press=self.send_message)
        layout.add_widget(self.send_button)
        
        return layout

    def send_message(self, instance):
        user_text = self.user_input.text.strip()
        if user_text:
            self.chat_display.text += f"\nSen: {user_text}\nKlaus: Bu harika bir soru!"
            self.user_input.text = ''

if __name__ == '__main__':
    KlausApp().run()

