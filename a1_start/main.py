import requests
from core.models import OSRMResponse, Point
from utils.folium_map import get_folium_map

host = "http://router.project-osrm.org"
service = "route"
version = "v1"
profile = "driving"

start_point = Point(longitude=30.323885, latitude=59.934214)
end_point = Point(longitude=30.313621, latitude=59.939763)
central_point = Point(longitude=30.318301, latitude=59.938333)

coordinates = (
    f"{start_point.longitude},{start_point.latitude};"
    f"{end_point.longitude},{end_point.latitude}"
)

url = f"{host}/{service}/{version}/{profile}/{coordinates}?overview=full&geometries=geojson"

response = requests.get(url)

# print(f'Response Status: {response.status_code}')
# print(f'********* DATA form server *********')
# print(f'{response.text}')
# print(f'{response.json()}')

data = OSRMResponse.model_validate(response.json())
route = data.routes[0]

folium_map = get_folium_map(
    central_point,
    markers=[start_point, end_point],
    path=route.geometry.coordinates,
    distance=route.distance,
    duration=route.duration,
)
output_file = "route_map.html"
folium_map.save(output_file)
print("Main исполнен!")
