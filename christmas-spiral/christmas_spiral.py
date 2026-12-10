import math

# Spiral

# Colors
purple = {"r": 50, "g": 0, "b": 120}
pink = {"r": 120, "g": 0, "b": 1}
orange = {"r": 90, "g": 1, "b": 0}
yellow = {"r": 90, "g": 7, "b": 0}
green = {"r": 90, "g": 7, "b": 0}
light_blue = {"r": 0, "g": 2, "b": 128}

colors = [purple, pink, orange, yellow, green, light_blue]

# Parameters
num_divisions = 24
radius = 0.9
angle = 0

y_initial_offset = -0.5
y_offset = 0
num_rings = 8

for ring_index in range(num_rings):
    for division_index in range(0, num_divisions):
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        y = y_offset + y_initial_offset

        x = round(x, 2)
        y = round(y, 2)
        z = round(z, 2)
        coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
        print("{\"op\": \"move\", " + coord_string + "},")

        angle += math.tau / num_divisions
        radius -= 0.004
        radius = max(radius, 0)
        y_offset += 0.006

        color_index = math.floor(division_index / 4)
        # print(division_index, color_index)
        color = colors[color_index]
        r = color["r"]
        g = color["g"]
        b = color["b"]
        color_string = f"\"r\":{r}, \"g\":{g}, \"b\":{b}"
        print("{\"op\": \"set_color\", " + color_string + "},")

    # color = colors[ring_index]


