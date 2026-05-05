# city_map = {}

# cities = ['Calgray', 'Vancouver', 'Toronto']

# city_map["Canada"] = []
# city_map["Canada"] += cities

# print(city_map)

# =======================
# To avoid initializing the list: use defaultdict(list)
from collections import defaultdict

city_map = defaultdict(list)

city_map["Canda"]+=['Calgray', 'Vancouver', 'Toronto']
city_map["USA"]+=['New York City', 'Austin', 'Seattle']
city_map["England"]+=['London', 'Manchester']

print(city_map.values())