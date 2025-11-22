from services.nasa_api import NasaAPI

nasaAPI = NasaAPI()


def getAsteroidsNearToEarth(date: str):
    """Get asteroids closer to earth"""
    print("calling getAsteroidsNearToEarth fetch tool")
    return nasaAPI.getAsteroidsNearToEarth(date)


def getAsteroidDetails(asteroid_id: str):
    """Get asteroid details like how close to earth it is, image of asteroid"""
    print("Calling getAsteroidDetails tool")
    return nasaAPI.getAsteriodDetails(asteroid_id=asteroid_id)
