# Constant by convention (UPPER_CASE)
BASE_URL = "https://www.banxico.org.mx/SieAPIRest/service/v1"

raw_series_id = "  sf43718 \n"
# Users copy IDs from the SIE site with stray whitespace and in lowercase.
norm_series_id = raw_series_id.strip().upper()

url = f'{BASE_URL}/series/{norm_series_id}/datos/oportuno'
print(url)
print(url.removeprefix('https://'))
# !r shows the repr, making hidden whitespace visible
print(f'raw input was: {raw_series_id!r}')

