from weather_client import WeatherClient


def main() -> None:
    client = WeatherClient(api_key='YOUR_API_KEY')

    current = client.current_weather('London')
    print('Current weather:', current)

    forecast = client.forecast('London')
    print('Forecast:', forecast)


if __name__ == '__main__':
    main()
