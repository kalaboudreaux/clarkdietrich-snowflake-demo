import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def generate_pricing_data(months=24):
    dates = pd.date_range(end=datetime.now(), periods=months, freq='ME')
    np.random.seed(42)
    base_prices = {'Hot Rolled Coil': 800, 'Cold Rolled': 1050, 'Galvanized': 1200}
    records = []
    for product, base in base_prices.items():
        trend = np.cumsum(np.random.randn(months) * 15) + base
        noise = np.random.randn(months) * 20
        prices = trend + noise
        for i, date in enumerate(dates):
            records.append({
                'date': date,
                'product': product,
                'market_price': round(prices[i], 2),
                'our_price': round(prices[i] * np.random.uniform(0.95, 1.05), 2),
                'optimized_price': round(prices[i] * np.random.uniform(1.02, 1.08), 2),
                'volume_tons': int(np.random.uniform(500, 5000)),
            })
    return pd.DataFrame(records)


def generate_quote_products():
    products = [
        {'sku': 'CD-362S125-25', 'name': '3-5/8" Steel Stud 25ga', 'category': 'Studs', 'base_price': 4.25, 'unit': 'per piece'},
        {'sku': 'CD-362T125-25', 'name': '3-5/8" Steel Track 25ga', 'category': 'Track', 'base_price': 3.85, 'unit': 'per piece'},
        {'sku': 'CD-600S162-20', 'name': '6" Steel Stud 20ga', 'category': 'Studs', 'base_price': 7.50, 'unit': 'per piece'},
        {'sku': 'CD-600T162-20', 'name': '6" Steel Track 20ga', 'category': 'Track', 'base_price': 6.90, 'unit': 'per piece'},
        {'sku': 'CD-150U125-18', 'name': '1-1/2" Channel 18ga', 'category': 'Channels', 'base_price': 5.60, 'unit': 'per piece'},
        {'sku': 'CD-200A125-16', 'name': '2" Angle 16ga', 'category': 'Angles', 'base_price': 6.20, 'unit': 'per piece'},
        {'sku': 'CD-362S125-20', 'name': '3-5/8" Steel Stud 20ga', 'category': 'Studs', 'base_price': 5.80, 'unit': 'per piece'},
        {'sku': 'CD-400S162-25', 'name': '4" Steel Stud 25ga', 'category': 'Studs', 'base_price': 4.95, 'unit': 'per piece'},
    ]
    return pd.DataFrame(products)


def generate_route_data():
    np.random.seed(123)
    warehouses = [
        {'name': 'Columbus, OH Plant', 'lat': 39.9612, 'lon': -82.9988},
        {'name': 'Chester, WV Plant', 'lat': 40.6151, 'lon': -80.5617},
        {'name': 'Middletown, OH Plant', 'lat': 39.5151, 'lon': -84.3983},
    ]
    destinations = [
        {'name': 'Detroit, MI', 'lat': 42.3314, 'lon': -83.0458},
        {'name': 'Chicago, IL', 'lat': 41.8781, 'lon': -87.6298},
        {'name': 'Pittsburgh, PA', 'lat': 40.4406, 'lon': -79.9959},
        {'name': 'Indianapolis, IN', 'lat': 39.7684, 'lon': -86.1581},
        {'name': 'Cincinnati, OH', 'lat': 39.1031, 'lon': -84.5120},
        {'name': 'Louisville, KY', 'lat': 38.2527, 'lon': -85.7585},
        {'name': 'Nashville, TN', 'lat': 36.1627, 'lon': -86.7816},
        {'name': 'Cleveland, OH', 'lat': 41.4993, 'lon': -81.6944},
        {'name': 'St. Louis, MO', 'lat': 38.6270, 'lon': -90.1994},
        {'name': 'Philadelphia, PA', 'lat': 39.9526, 'lon': -75.1652},
    ]
    routes = []
    for i in range(15):
        origin = warehouses[i % 3]
        dest = destinations[i % len(destinations)]
        distance = np.random.uniform(100, 600)
        routes.append({
            'route_id': f'RT-{1000 + i}',
            'origin': origin['name'],
            'origin_lat': origin['lat'],
            'origin_lon': origin['lon'],
            'destination': dest['name'],
            'dest_lat': dest['lat'],
            'dest_lon': dest['lon'],
            'distance_miles': round(distance, 1),
            'optimized_distance': round(distance * np.random.uniform(0.82, 0.92), 1),
            'current_time_hrs': round(distance / 45, 1),
            'optimized_time_hrs': round(distance * 0.87 / 50, 1),
            'fuel_gallons': round(distance / 6.5, 1),
            'optimized_fuel': round(distance * 0.87 / 7.2, 1),
            'load_weight_tons': round(np.random.uniform(10, 42), 1),
        })
    return pd.DataFrame(routes)


def generate_fleet_telematics():
    np.random.seed(77)
    vehicles = [f'TRUCK-{i:03d}' for i in range(1, 21)]
    records = []
    for v in vehicles:
        records.append({
            'vehicle_id': v,
            'avg_speed_mph': round(np.random.uniform(35, 62), 1),
            'idle_time_pct': round(np.random.uniform(5, 25), 1),
            'fuel_efficiency_mpg': round(np.random.uniform(5.5, 8.2), 1),
            'miles_today': round(np.random.uniform(50, 400), 0),
            'status': np.random.choice(['En Route', 'Loading', 'Idle', 'Maintenance'], p=[0.5, 0.2, 0.2, 0.1]),
            'on_time_pct': round(np.random.uniform(75, 99), 1),
        })
    return pd.DataFrame(records)


def generate_marketplace_data(months=12):
    dates = pd.date_range(end=datetime.now(), periods=months, freq='ME')
    np.random.seed(55)
    records = []
    for i, date in enumerate(dates):
        hrc = 750 + np.cumsum(np.random.randn(1) * 30)[0] + i * 5
        records.append({
            'date': date,
            'hrc_price_per_ton': round(hrc + np.random.randn() * 20, 2),
            'scrap_price': round(hrc * 0.35 + np.random.randn() * 10, 2),
            'freight_index': round(100 + np.random.randn() * 5 + i * 0.5, 1),
            'demand_index': round(100 + np.random.randn() * 8, 1),
            'internal_margin_pct': round(np.random.uniform(12, 22), 1),
            'forecast_accuracy_without_marketplace': round(np.random.uniform(68, 78), 1),
            'forecast_accuracy_with_marketplace': round(np.random.uniform(85, 95), 1),
        })
    return pd.DataFrame(records)


def generate_skid_data():
    np.random.seed(99)
    items = []
    for i in range(12):
        w = np.random.choice([2, 3, 4, 6])
        h = np.random.choice([2, 3, 4])
        items.append({'id': i + 1, 'width': w, 'height': h, 'weight_lbs': w * h * 15 + np.random.randint(10, 50)})
    return items
