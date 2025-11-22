from services.base_http_client import BaseHTTPClient
import os
from dotenv import load_dotenv

load_dotenv()


class NasaAPI:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["NASA_URL"])
        self.api_key = os.environ["NASA_API_KEY"]

    def getClosestAsteroidApproach(self, date: str):
        response = self.client.getCall(
            f"neo/rest/v1/feed?start_date={date}&end_date={date}&api_key={self.api_key}")
        nearEarthObjects = response["near_earth_objects"]
        asteroids = []
        for k, closeAsteroids in nearEarthObjects.items():

            for asteroid in closeAsteroids:
                asteroidDict = {}
                asteroidDict["id"] = asteroid["id"]
                asteroidDict["name"] = asteroid["name"]
                asteroidDict["dangerous"] = asteroid["is_potentially_hazardous_asteroid"]
                if len(asteroid["close_approach_data"]) > 0:
                    asteroidDict["relative_velocity_kmph"] = asteroid["close_approach_data"][0]["relative_velocity"]["kilometers_per_hour"]
                asteroidDict["diameterInMeters"] = asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"]
                asteroids.append(asteroidDict)
        return asteroids

    def getAsteriodDetails(self, asteroid_id: str):
        response = self.client.getCall(
            f"neo/rest/v1/neo/{asteroid_id}?api_key={self.api_key}")
        responseDict = {}
        responseDict["name"] = response["name"]
        responseDict["image_url"] = response["nasa_jpl_url"]
        if len(response["close_approach_data"]) > 0:
            responseDict["close_approach_data"] = response["close_approach_data"][-1]
        responseDict["estimated_diameter"] = response["estimated_diameter"]
        return responseDict
