from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from weather import get_weather

class WeatherAppLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 20
        
        # Title label
        self.title_label = Label(
            text='Weather App',
            font_size=24,
            size_hint_y=None,
            height=50
        )
        self.add_widget(self.title_label)
        
        # City input
        self.city_input = TextInput(
            hint_text='Enter city name',
            size_hint_y=None,
            height=50,
            multiline=False
        )
        self.add_widget(self.city_input)
        
        # Get Weather button
        self.weather_button = Button(
            text='Get Weather',
            size_hint_y=None,
            height=50
        )
        self.weather_button.bind(on_press=self.get_weather_data)
        self.add_widget(self.weather_button)
        
        # Weather output
        self.weather_output = Label(
            text='',
            font_size=18,
            size_hint_y=1,
            halign='center',
            valign='middle'
        )
        self.add_widget(self.weather_output)

    def get_weather_data(self, instance):
        city = self.city_input.text.strip()
        if not city:
            self.weather_output.text = "Please enter a city name"
            return
            
        self.weather_button.disabled = True
        self.weather_button.text = "Fetching..."
        
        try:
            weather_data = get_weather(city)
            self.weather_output.text = f"Weather in {city}:
{weather_data}"
            self.city_input.text = ""
        except Exception as e:
            self.weather_output.text = f"Error: {str(e)}"
        finally:
            self.weather_button.disabled = False
            self.weather_button.text = "Get Weather"


class WeatherApp(App):
    def build(self):
        return WeatherAppLayout()

if __name__ == '__main__':
    WeatherApp().run()
