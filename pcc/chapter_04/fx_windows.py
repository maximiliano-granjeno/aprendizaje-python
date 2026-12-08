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
# Number of moving-average windows to print
N_WINDOWS = 10
# What-if: replace the last observation with 18.5000 and recompute the mean.
SCENARIO_LAST = 18.5000

series_id, series_name, units = SERIES
print(f"{series_id} | {series_name} | {units}")

# Split RAW into two parallel lists: dates and values
dates = [row[0] for row in RAW]
values = [col[1] for col in RAW]

# "N/E" marks days with no published rate (e.g., bank holidays)
skipped = values.count("N/E")
valid = len(RAW) - skipped
print(f"Observations: {len(RAW)} raw, {valid} valid, {skipped} skipped (N/E)")

[
    (dates.pop(values.index("N/E")), values.pop(values.index("N/E")))
    for x in range(skipped)
]

val_conv = [float(x) for x in values]

print(f"Min: {min(val_conv):.4f} on {dates[val_conv.index(min(val_conv))]}")
print(f"Max: {max(val_conv):.4f} on {dates[val_conv.index(max(val_conv))]}")
print(f"Mean: {(sum(val_conv) / valid):.4f}")

daily_move = [abs(y - x) for (x, y) in list(zip(val_conv, val_conv[1:]))]
largest_daily_move = max(daily_move)
ldm_index = daily_move.index(largest_daily_move)
print(f"Largest daily move: {largest_daily_move:+.4f} on {dates[ldm_index + 1]}")

print(f"{WINDOW}-day moving average ({N_WINDOWS} windows):")
moving_average = [(sum(val_conv[x : WINDOW + x]) / WINDOW) for x in range(N_WINDOWS)]


for x, y in list(zip(range(N_WINDOWS), moving_average)):
    print(f"  {dates[(WINDOW - 1) + x]}  {y:.4f}")

train_obs = round(valid * TRAIN_SHARE)
test_obs = valid - train_obs

print(f"Train: {train_obs} obs ({dates[0]} -> {dates[train_obs - 1]})")
print(
    f"Test: {test_obs} obs ({dates[train_obs]} -> {dates[(train_obs + test_obs) - 1]})"
)
print(
    f"Scenario mean (last = {SCENARIO_LAST:.4f}): {((sum(val_conv[:-1]) + SCENARIO_LAST) / valid):.4f}"
)
print(f"Original last value: {val_conv[-1]}")
