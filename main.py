from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
from kivy.core.window import Window

Window.size = (360, 640)

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: 20
    spacing: 15

    TextInput:
        id: hex_input
        hint_text: "HEX kodu gir (#ff0000)"
        multiline: False
        size_hint_y: None
        height: "48dp"

    Button:
        text: "DÖNÜŞTÜR"
        size_hint_y: None
        height: "50dp"
        background_color: (0.2, 0.6, 1, 1)
        on_press: app.convert()

    Label:
        id: result_label
        text: ""
        size_hint_y: None
        height: "40dp"

    TextInput:
        id: rgb_input
        hint_text: "RGB kodu gir (255,0,0)"
        multiline: False
        size_hint_y: None
        height: "48dp"
'''

class ColorConverterApp(App):

    def build(self):
        return Builder.load_string(KV)

    def convert(self):
        hex_text = self.root.ids.hex_input.text.strip()
        rgb_text = self.root.ids.rgb_input.text.strip()

        try:
            # HEX -> RGB
            if hex_text.startswith("#"):
                hex_text = hex_text.lstrip("#")
                r = int(hex_text[0:2], 16)
                g = int(hex_text[2:4], 16)
                b = int(hex_text[4:6], 16)
                self.root.ids.rgb_input.text = f"{r},{g},{b}"
                self.root.ids.result_label.text = "HEX → RGB başarılı"

            # RGB -> HEX
            elif "," in rgb_text:
                r, g, b = map(int, rgb_text.split(","))
                hex_code = "#{:02x}{:02x}{:02x}".format(r, g, b)
                self.root.ids.hex_input.text = hex_code
                self.root.ids.result_label.text = "RGB → HEX başarılı"

            else:
                self.root.ids.result_label.text = "Geçersiz giriş"

        except:
            self.root.ids.result_label.text = "Hata! Format yanlış"

if __name__ == "__main__":
    ColorConverterApp().run()