from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
import requests
from urllib.parse import quote

app = FastAPI()

USER_AGENT = {"User-Agent": "moorfo-sea/1.0 (hi@moorfo.uz)"}

@app.get("/search-address/")
def search_address(
    q: str = Query(..., description="Qidirilayotgan manzil"),
    lat: float = Query(..., description="Foydalanuvchi lat koordinatasi"),
    lon: float = Query(..., description="Foydalanuvchi lon koordinatasi")
):
    # 1. Nominatim dan variantlarni olish
    url = f"https://nominatim.openstreetmap.org/search?q={quote(q)}&format=json&limit=5"
    places = requests.get(url, headers=USER_AGENT).json()

    if not places:
        return JSONResponse({"error": "Manzil topilmadi"}, status_code=404)

    # 2. OSRM uchun koordinatalar tayyorlash
    coords = f"{lon},{lat};"
    coords += ";".join([f"{p['lon']},{p['lat']}" for p in places])

    osrm_url = f"http://router.project-osrm.org/table/v1/driving/{coords}?sources=0&annotations=distance,duration"
    res = requests.get(osrm_url, headers=USER_AGENT).json()

    if res.get("code") != "Ok":
        return JSONResponse({"error": "OSRM xato", "detail": res}, status_code=500)

    distances = res.get("distances", [[0]])[0][1:]
    durations = res.get("durations", [[0]])[0][1:]

    # 3. Natijalarni yig‘ish
    variants = []
    for i, p in enumerate(places):
        variants.append({
            "name": p["display_name"],
            "lat": p["lat"],
            "lon": p["lon"],
            "distance_km": round(distances[i] / 1000, 2) if i < len(distances) else None,
            "duration_min": round(durations[i] / 60, 1) if i < len(durations) else None
        })

    return variants
