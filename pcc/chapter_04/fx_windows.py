import copy
import itertools

SERIES = ("SF43718", "FIX", "MXN per USD")

RAW = [
    ["16/11/2026", "N/E"],
    ["17/11/2026", "17.2140"],
    ["18/11/2026", "17.1980"],
    ["19/11/2026", "17.2565"],
    ["20/11/2026", "17.3010"],
    ["23/11/2026", "17.3815"],
    ["24/11/2026", "17.3402"],
    ["25/11/2026", "17.2877"],
    ["26/11/2026", "17.2290"],
    ["27/11/2026", "17.2455"],
    ["30/11/2026", "17.1693"],
    ["01/12/2026", "17.1204"],
    ["02/12/2026", "17.0871"],
    ["03/12/2026", "17.0520"],
    ["04/12/2026", "17.0985"],
]

WINDOW = 5
TRAIN_SHARE = 0.8
# What-if: replace the last observation with 18.5000 and recompute the mean.
SCENARIO_LAST = 18.5000

series_id, series_name, units = SERIES
print(f"{series_id} | {series_name} | {units}")

# Split RAW into two parallel lists: dates and values
dates = [row[0] for row in RAW]
values = [row[1] for row in RAW]

# "N/E" marks days with no published rate (e.g., bank holidays)
skipped = values.count("N/E")
valid = len(RAW) - skipped
print(f"Observations: {len(RAW)} raw, {valid} valid, {skipped} skipped (N/E)")

dates = [dates[i] for (i, value) in enumerate(values) if value != "N/E"]
values = [x for x in values if x != "N/E"]

val_conv = [float(x) for x in values]
min_val = min(val_conv)
max_val = max(val_conv)
print(f"Min: {min_val:.4f} on {dates[val_conv.index(min_val)]}")
print(f"Max: {max_val:.4f} on {dates[val_conv.index(max_val)]}")
print(f"Mean: {(sum(val_conv) / valid):.4f}")

daily_move = [y - x for (x, y) in itertools.pairwise(val_conv)]
largest_daily_move = max(daily_move, key=abs)
ldm_index = daily_move.index(largest_daily_move)
print(f"Largest daily move: {largest_daily_move:+.4f} on {dates[ldm_index + 1]}")

n_windows = max(0, valid - (WINDOW - 1))

print(f"{WINDOW}-day moving average ({n_windows} windows):")
moving_average = [(sum(val_conv[x : WINDOW + x]) / WINDOW) for x in range(n_windows)]

for x in range(n_windows):
    print(f"  {dates[(WINDOW - 1) + x]}  {moving_average[x]:.4f}")

train_obs = round(valid * TRAIN_SHARE)
test_obs = valid - train_obs

print(f"Train: {train_obs} obs ({dates[0]} -> {dates[train_obs - 1]})")
print(
    f"Test: {test_obs} obs ({dates[train_obs]} -> {dates[(train_obs + test_obs) - 1]})"
)

scenario = copy.deepcopy(RAW)
scenario[-1][1] = f"{SCENARIO_LAST:.4f}"

sc_vals = [float(x[1]) for x in scenario if x[1] != "N/E"]
sc_mean = sum(sc_vals) / len(sc_vals)

print(f"Scenario mean (last = {SCENARIO_LAST:.4f}): {sc_mean:.4f}")
print(f"Original last value: {RAW[-1][1]}")
