import sys
import requests
import os
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import *

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("Enter a city to get weather", self)
        self.emoji_label = QLabel("🌍", self)
        self.description_label = QLabel("Weather information will appear here", self)
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setGeometry(300, 300, 400, 500)

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QLabel, QPushButton{
               font-family: calibri;
            }
            QLabel#city_label{
               font-size: 40px;
               font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
                padding: 10px;
                border: 2px solid #ccc;
                border-radius: 5px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
                padding: 10px;
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton#get_weather_button:hover{
                background-color: #45a049;
            }
            QLabel#temperature_label{
                font-size: 75px;
                font-weight: bold;
                color: #333;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: Segoe UI emoji;                
            }
            QLabel#description_label{
                font-size: 20px;
                color: #666;
                font-style: italic;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)
        self.city_input.returnPressed.connect(self.get_weather)

    def get_api_key(self):
        """Get API key from environment variable or return default for demo"""
        api_key = os.getenv('OPENWEATHER_API_KEY')
        if not api_key:
            api_key = "d36028fac53bb713086111f8548a1422"
        return api_key

    def get_weather(self):
        city = self.city_input.text().strip()
        if not city:
            self.display_error("Please enter a city name")
            return

        API_KEY = self.get_api_key()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

        try:
            response = requests.get(url, timeout=10)
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)
            else:
                if data["cod"] == "404":
                    self.display_error("City not found. Please check the spelling.")
                elif data["cod"] == 401:
                    self.display_error("Invalid API key. Please check your configuration.")
                else:
                    self.display_error(f"Error: {data.get('message', 'Unknown error occurred')}")

        except requests.exceptions.HTTPError as http_error:
            error_messages = {
                400: "Bad Request: The server could not understand the request.",
                401: "Unauthorized: Invalid API key.",
                403: "Forbidden: Access denied.",
                404: "Not Found: City not found.",
                500: "Internal Server Error: Server error occurred.",
                502: "Bad Gateway: Server received invalid response."
            }
            message = error_messages.get(response.status_code, f"HTTP error: {http_error}")
            self.display_error(message)
            
        except requests.exceptions.ConnectionError:
            self.display_error("Connection error: Please check your internet connection.")
            
        except requests.exceptions.Timeout:
            self.display_error("Timeout error: Request took too long. Please try again.")
            
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects: URL may be incorrect.")
            
        except requests.exceptions.RequestException as e:
            self.display_error(f"Request failed: {str(e)}")
            
        except Exception as e:
            self.display_error(f"Unexpected error: {str(e)}")

    def display_error(self, message):
        """Display error message to the user"""
        self.temperature_label.setStyleSheet("font-size: 30px; color: #d32f2f; font-weight: bold;")
        self.temperature_label.setText("❌ Error")
        self.emoji_label.setText("⚠️")
        self.description_label.setText(message)
        self.description_label.setStyleSheet("font-size: 16px; color: #d32f2f;")

    def display_weather(self, data):
        """Display weather information"""
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.67
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"].title()
        city_name = data["name"]
        country = data["sys"]["country"]

        self.temperature_label.setStyleSheet("""
            font-size: 75px;
            font-weight: bold;
            color: #333;
        """)
        self.description_label.setStyleSheet("""
            font-size: 20px;
            color: #666;
            font-style: italic;
        """)

        self.temperature_label.setText(f"{temperature_f:.0f}°F")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(f"{weather_description} in {city_name}, {country}")
    
    @staticmethod
    def get_weather_emoji(weather_id):
        """Return appropriate emoji based on weather ID"""
        if 200 <= weather_id <= 232:
            return "⛈️"  # Thunderstorm
        elif 300 <= weather_id <= 321:
            return "🌦️"  # Drizzle
        elif 500 <= weather_id <= 531:
            return "🌧️"  # Rain
        elif 600 <= weather_id <= 622:
            return "❄️"  # Snow
        elif 701 <= weather_id <= 741:
            return "🌫️"  # Fog/Mist
        elif weather_id == 762:
            return "🌋"  # Volcanic ash
        elif weather_id == 771:
            return "🌬️"  # Squalls
        elif weather_id == 781:
            return "🌪️"  # Tornado
        elif weather_id == 800:
            return "☀️"  # Clear sky
        elif 801 <= weather_id <= 804:
            return "☁️"  # Clouds
        else:
            return "🌍"  # Default

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())