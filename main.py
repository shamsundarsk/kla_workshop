import json
import math

def generate_hex_grid_for_rectangles(input_data):
    side = 10  # Hexagon side length / radius 'a'
    care_areas = [
[ 0, 0, 4, 4], [19, 0, 4, 4],
[10, 1, 4, 3], [11, 30, 4, 4]
]  # Format: [x, y, width, height]
    
    # Flat-top (horizontal) hexagon dimensions
    dx = 1.5 * side
    dy = math.sqrt(3) * side
    y_stagger = dy / 2.0
    
    placed_hexagons = []
    
    for rect in care_areas:
        rx, ry, rw, rh = rect
        x_min, y_min = rx, ry
        x_max, y_max = rx + rw, ry + rh
        
        # Calculate column indices covering [x_min, x_max]
        # Start slightly before x_min so the hexagon's right edge covers x_min
        col_start = math.floor((x_min - side / 2.0) / dx)
        col_end = math.ceil((x_max + side / 2.0) / dx)
        
        for col in range(col_start, col_end + 1):
            cx = col * dx
            
            # Shift odd columns vertically by half a hexagon height
            y_offset = y_stagger if (col % 2 != 0) else 0.0
            
            # Calculate row indices covering [y_min, y_max]
            row_start = math.floor((y_min - y_offset) / dy)
            row_end = math.ceil((y_max - y_offset) / dy)
            
            for row in range(row_start, row_end + 1):
                cy = row * dy + y_offset
                
                # Check if the hexagon's bounding box overlaps the rectangle
                if (cx + side >= x_min and cx - side <= x_max and
                    cy + y_stagger >= y_min and cy - y_stagger <= y_max):
                    
                    coord = [round(cx, 6), round(cy, 6)]
                    if coord not in placed_hexagons:
                        placed_hexagons.append(coord)
                        
    return placed_hexagons


with open(r"Milestone1_input.json", "r") as file:
    input_data = json.load(file)
    hex_centers = generate_hex_grid_for_rectangles(input_data)

print(f"Total Hexagons Placed: {len(hex_centers)}")
print("Coordinates [x, y]:")
for center in hex_centers:
    print(center)
