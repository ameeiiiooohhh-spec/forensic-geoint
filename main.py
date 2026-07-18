def check_sources(latitude, longitude, start_date, end_date):
    print(f"\n Available Sources")
    print(f"Location: {latitude}, {longitude}")
    print(f"Period: {start_date} to {end_date}")
    print("\nSources:")

    sources = [
        "Sentinel-2 (10m,every 5 days)",
        "Sentinel-1 Rader (penetrates clouds)",
        "landsat 8/9 (30m, every 16 days)",
        "MODIS (daily, 259m)",
        "ASTER (thermal, 15m)",
    ]
    for source in sources:
        print(source)
check_sources(
    latitude=24.7136,
    longitude=46.6753,
    start_date="2020-01-01",
    end_date="2030-12-31"
            )
