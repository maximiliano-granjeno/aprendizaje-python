BASE_URL = "https://www.banxico.org.mx/SieAPIRest/service/v1"

raw_series_id = "  sf43718 \n"
norm_series_id = raw_series_id.strip().upper()

print(f"{BASE_URL}/series/{norm_series_id}/datos/oportuno")
print(f"{BASE_URL.removeprefix('https://')}/series/{norm_series_id}/datos/oportuno")
print(f"raw input was: {raw_series_id!r}")

