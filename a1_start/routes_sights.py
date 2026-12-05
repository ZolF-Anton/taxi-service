import requests
from core.models import OSRMResponse
from sightSeens import landmarks

host = "http://router.project-osrm.org"
service = "route"
version = "v1"
profile = "driving"


start = landmarks[0]
end = landmarks[1]

coordinates = f"{start.location.longitude},{start.location.latitude};{end.location.longitude},{end.location.latitude}"

url = f"{host}/{service}/{version}/{profile}/{coordinates}?overview=full&geometries=geojson"

response = requests.get(url)
data = OSRMResponse.model_validate(response.json())
route = data.routes[0]

print(f"Маршрут {start.name} ---> {end.name} ")
print(f"Время в пути  {route.distance / 1000:.2f} км")
print(f"Время в пути  {route.duration / 60:.1f} мин")
