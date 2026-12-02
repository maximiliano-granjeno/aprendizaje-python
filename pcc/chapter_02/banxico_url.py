# Constant by convention (UPPER_CASE)
BASE_URL = "https://www.banxico.org.mx/SieAPIRest/service/v1"

raw_series_id = "  sf43718 \n"
# Normalize user input
norm_series_id = raw_series_id.strip().upper()

# Reuse BASE_URL instead of hardcoding the full Banxico URL
print(f"{BASE_URL}/series/{norm_series_id}/datos/oportuno")
print(f"{BASE_URL.removeprefix('https://')}/series/{norm_series_id}/datos/oportuno")
# !r shows the rept, making hidden whitespace visible
print(f"raw input was: {raw_series_id!r}")

