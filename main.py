from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class Calculator(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 1

        self.display = TextInput(
            font_size=32,
            readonly=True,
            halign="right"
        )
        self.add_widget(self.display)

        buttons = [
            ["C", "⌫", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "", ""]
        ]

        grid = GridLayout(cols=4)

        for row in buttons:
            for item in row:
                if item == "":
                    btn = Button(text="", disabled=True)
                else:
                    btn = Button(text=item, font_size=24)
                    btn.bind(on_press=self.button_press)

                grid.add_widget(btn)

        self.add_widget(grid)

    def button_press(self, instance):
        text = instance.text

        if text == "C":
            self.display.text = ""

        elif text == "⌫":
            self.display.text = self.display.text[:-1]

        elif text == "=":
            try:
                self.display.text = str(eval(self.display.text))
            except:
                self.display.text = "Error"

        else:
            self.display.text += text


class CalculatorApp(App):
    def build(self):
        return Calculator()


CalculatorApp().run()