import math
import json
from collections import deque
from shapely.geometry import Polygon, box


def flood_fill(rect, a):
    x, y, w, h = rect
    area = box(x, y, x+w, y+h)

    dx = 1.5 * a
    dy = math.sqrt(3) * a

    directions = [
        (dx, dy/2), (dx, -dy/2),
        (-dx, dy/2), (-dx, -dy/2),
        (0, dy), (0, -dy)
    ]

    q = deque([(x+w/2, y+h/2)])
    visited = set()
    result = []

    while q:
        cx, cy = q.popleft()

        key = (round(cx, 6), round(cy, 6))

        if key in visited:
            continue

        visited.add(key)

        hexagon = Polygon([
            (cx + a*math.cos(i*math.pi/3),
             cy + a*math.sin(i*math.pi/3))
            for i in range(6)
        ])

        if hexagon.intersection(area).area > 0:
            result.append((cx, cy))

            for i, j in directions:
                q.append((cx+i, cy+j))

    return result


with open("Milestone1_input.json") as f:
    data = json.load(f)

all_centres = []

for d in data:
    total = []

    for rect in d["care_areas"]:
        total.extend(flood_fill(rect, d["side"]))

    print("Total hexagons:", len(total))
    print("Centres:", total)
    all_centres.append(total)

with open("outputvs.json", "w") as f:
    json.dump(all_centres, f, indent=4)
        

