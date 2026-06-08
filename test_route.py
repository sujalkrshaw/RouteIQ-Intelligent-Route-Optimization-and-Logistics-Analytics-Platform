from src.route_optimizer import RouteOptimizer

optimizer = RouteOptimizer()

optimizer.load_from_csv("data/routes.csv")

path, distance = optimizer.get_shortest_path(
    "A",
    "E"
)

print("Path:", path)
print("Distance:", distance)