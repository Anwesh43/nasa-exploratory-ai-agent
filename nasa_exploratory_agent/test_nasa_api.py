from services.nasa_api import NasaAPI
import time
nasaApi = NasaAPI()

print("Getting nearest asteroids")
print(nasaApi.getClosestAsteroidApproach("2025-11-06"))
time.sleep(1)

print("Getting asteroid detail")
print(nasaApi.getAsteriodDetails("54555313"))
