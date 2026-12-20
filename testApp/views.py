from django.shortcuts import render
import requests

def weather(request):
    # 都市と座標の辞書
    locations = {
        'Kanazawa': {'lat': 36.59, 'lon': 136.60},
        'Tokyo': {'lat': 35.68, 'lon': 139.76},
        'Osaka': {'lat': 34.69, 'lon': 135.50},
        'Sapporo': {'lat': 43.06, 'lon': 141.35},
        'Naha': {'lat': 26.21, 'lon': 127.68},
    }

    # デフォルトは金沢
    city_name = 'Kanazawa'

    if request.GET.get('city') and request.GET.get('city') in locations:
        city_name = request.GET.get('city')

    # 緯度・経度を取得
    lat = locations[city_name]['lat']
    lon = locations[city_name]['lon']

    # 天気APIにアクセス
    api_url = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true'
    response = requests.get(api_url)
    weather_data = response.json()

    context = {
        'city_name': city_name,
        'weather': weather_data.get('current_weather', {}),
    }

    return render(request, 'weather.html', context)


def pokemon(request):
    # ポケモンの名前を取得（初期値はピカチュウ）
    pokemon_name = request.GET.get('name', 'pikachu')

    # PokeAPIにアクセス
    api_url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_name}'
    response = requests.get(api_url)
    pokemon_data = response.json()

    context = {
        'pokemon': pokemon_data,
    }

    return render(request, 'pokemon.html', context)
