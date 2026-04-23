from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# PASTE YOUR KEY INSIDE THE QUOTES BELOW
API_KEY = "46d22a7f75d4e9fbee1faa3450b46f8e"

@app.route('/')
def home():
    return "Weather API is running! Use /weather?city=YourCity to get data."

@app.route('/weather', methods=['GET'])
def get_weather():
    # 1. Get the city name from the URL (e.g., ?city=London)
    city = request.args.get('city')
    
    if not city:
        return jsonify({"error": "Please provide a city name!"}), 400

    # 2. Build the URL to talk to OpenWeatherMap
    # units=metric gives you Celsius. Use units=imperial for Fahrenheit.
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # 3. Send the request and get the response
    response = requests.get(url)
    data = response.json()

    # 4. Check if the city exists
    if data.get("cod") != 200:
        return jsonify({"error": "City not found. Check the spelling!"}), 404

    # 5. Send back ONLY the clean data we need
    return jsonify({
        "city": data['name'],
        "temperature": data['main']['temp'],
        "humidity": data['main']['humidity'],
        "description": data['weather'][0]['description']
    })

if __name__ == '__main__':
    app.run(debug=True)