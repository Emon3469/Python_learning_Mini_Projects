# Python Mini Projects Collection

This repository contains a collection of Python mini projects demonstrating various programming concepts and practical applications. Each project is self-contained and serves as a learning example or utility tool.

## 📁 Projects Overview

### 1. 🔗 Automate LinkedIn Connection
**Location:** `Automate LinkedIn Connection/`

A web automation tool that automatically sends connection requests on LinkedIn using Selenium WebDriver.

**Features:**
- Automated LinkedIn login
- Search for specific job titles (e.g., "Software Engineer")
- Navigate to People section in search results
- Send connection requests with customizable limits
- Robust error handling and multiple selector fallbacks
- Rate limiting to avoid being flagged

**Dependencies:**
- `selenium==4.15.2`
- `webdriver-manager==4.0.1`

**Setup:**
```bash
cd "Automate LinkedIn Connection"
pip install -r requirements.txt
# Update main.py with your LinkedIn credentials
python main.py
```

**⚠️ Important:** Update the email and password in `main.py` before running. Use responsibly and in accordance with LinkedIn's terms of service.

---

### 2. 💳 Credit Card Validator
**Location:** `Credit Card Validator/`

A simple credit card number validator using the Luhn algorithm to check if a credit card number is mathematically valid.

**Features:**
- Validates credit card numbers using Luhn algorithm
- Handles spaces and dashes in input
- Quick validation feedback

**Setup:**
```bash
cd "Credit Card Validator"
python main.py
```

**Usage:**
Enter a credit card number when prompted. The program will validate it and display "VALID" or "INVALID".

---

### 3. 📢 Desktop Notifier
**Location:** `Desktop Notifier/`

A news notification system that fetches RSS feeds and displays news headlines as desktop notifications.

**Features:**
- Fetches news from RSS feeds (The Daily Star)
- Displays desktop notifications with news titles and descriptions
- Configurable notification timing
- Error handling for network issues

**Dependencies:**
- `requests`
- `plyer`

**Setup:**
```bash
cd "Desktop Notifier"
pip install -r requirements.txt
python main.py
```

**Customization:**
Modify `RSS_FEED_URL` in `topnews.py` to use different news sources.

---

### 4. 🛒 Shopping Cart
**Location:** `Shopping cart/`

A simple command-line shopping cart application for calculating total bill amounts.

**Features:**
- Add multiple food items with prices
- Calculate total bill
- Display cart contents
- Simple and intuitive interface

**Setup:**
```bash
cd "Shopping cart"
python main.py
```

**Usage:**
Enter food items and their prices. Type 'q' to quit and see your total bill.

---

### 5. 🤖 Project Bot
**Location:** `project-bot/`

A Flask-based SMS bot that performs Google searches and returns results via Twilio messaging.

**Features:**
- Flask web server for handling SMS webhooks
- Google search integration
- Twilio SMS response functionality
- Returns top 3 search results

**Dependencies:**
- `flask`
- `googlesearch-python`
- `twilio`

**Setup:**
```bash
cd "project-bot"
pip install flask googlesearch-python twilio
python main.py
```

**Configuration:**
Set up Twilio webhook URL pointing to your server's endpoint.

---

### 6. 🌤️ Weather App
**Location:** `weather App/`

A PyQt5-based GUI weather application that fetches real-time weather data using OpenWeatherMap API.

**Features:**
- Modern GUI interface with PyQt5
- Real-time weather data from OpenWeatherMap
- Temperature display in Fahrenheit
- Weather condition emojis
- Comprehensive error handling
- Responsive design with custom styling

**Dependencies:**
- `PyQt5`
- `requests`

**Setup:**
```bash
cd "weather App"
pip install PyQt5 requests
# Set your OpenWeatherMap API key as environment variable
set OPENWEATHER_API_KEY=your_api_key_here
python main.py
```

**API Key:**
Get a free API key from [OpenWeatherMap](https://openweathermap.org/api) and set it as an environment variable `OPENWEATHER_API_KEY`.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### General Setup
1. Clone or download this repository
2. Navigate to the specific project folder
3. Install required dependencies (if any)
4. Run the main.py file

### Installing Dependencies
For projects with `requirements.txt`:
```bash
pip install -r requirements.txt
```

For projects without requirements files, install dependencies manually as listed in each project's section.

## 📝 Notes

- Each project is independent and can be run separately
- Some projects require external APIs or services (LinkedIn, OpenWeatherMap, Twilio)
- Always review and update credentials/API keys before running automation scripts
- Use automation tools responsibly and in accordance with service terms

## 🤝 Contributing

Feel free to fork this repository and add your own mini projects or improve existing ones!

## 📄 License

These projects are for educational purposes. Please respect the terms of service of any external APIs or services used.