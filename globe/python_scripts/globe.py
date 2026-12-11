import math

# Spiral

# Colors
violet = {"r": 15, "g": 0, "b": 40}
purple = {"r": 50, "g": 0, "b": 120}
magenta = {"r": 50, "g": 0, "b": 50}
pink = {"r": 120, "g": 0, "b": 1}
light_pink = {"r": 160, "g": 0, "b": 2}
red = {"r": 120, "g": 0, "b": 0}
orange = {"r": 90, "g": 1, "b": 0}
yellow = {"r": 90, "g": 7, "b": 0}
lime = {"r": 2, "g": 20, "b": 0}
green = {"r": 0, "g": 25, "b": 0}
teal = {"r": 0, "g": 10, "b": 60}
light_blue = {"r": 0, "g": 2, "b": 128}
indigo = {"r": 10, "g": 0, "b": 90}

colors = [purple, magenta, light_pink, orange, yellow, orange, pink, magenta]

# Parameters
num_divisions = 24 # drawing divisions
num_longitude_divisions = 24
num_latitude_divisions = 12
initial_radius = 0.72
radius = initial_radius
angle = 0
angle_animation_offset = 0

y_initial_offset = -0.1
y_offset = 0
num_rings = 5

# Set position
x = radius * math.cos(angle)
z = radius * math.sin(angle)
y = y_offset + y_initial_offset

x = round(x, 2)
y = round(y, 2)
z = round(z, 2)
coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
print("{\"op\": \"move\", " + coord_string + "},")

longitude_radii = []
longitude_angle = 0

# Create spiral by drawing circles that decrease in radii
# and increase in y position

for division_index in range(0, num_divisions):

    # Set color
    color_index = math.floor(division_index / (num_divisions / len(colors)))
    # print(division_index, color_index)
    color = colors[color_index]
    r = color["r"]
    g = color["g"]
    b = color["b"]

    color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
    print("{\"op\": \"set_color\", " + color_string + "},")

    # Set position
    x = radius * math.cos(angle)
    y = radius * math.sin(angle)

    distance = math.sqrt(x * x + y * y)
    longitude_radii.append(distance)

    # round to 2 d.p.
    x = round(x, 2)
    y = round(y, 2)
    z = round(z, 2)

    coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
    print("{\"op\": \"move\", " + coord_string + "},")

    angle += math.tau / num_divisions

# Set color
color_index = math.floor(division_index / (num_divisions / len(colors)))
# print(division_index, color_index)
color = colors[color_index]
r = 0
g = 0
b = 0

color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
print("{\"op\": \"set_color\", " + color_string + "},")

for longitude_index in range(0, num_longitude_divisions):
    color_index = math.floor(division_index / (num_divisions / len(colors)))
    # print(division_index, color_index)
    color = colors[color_index]
    r = color["r"]
    g = color["g"]
    b = color["b"]

    color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
    print("{\"op\": \"set_color\", " + color_string + "},")

    x = longitude_radii[division_index] * math.cos(longitude_angle)
    z = longitude_radii[division_index] * math.sin(longitude_angle)

    y = radius * math.sin(angle)

    # round to 2 d.p.
    x = round(x, 2)
    y = round(y, 2)
    z = round(z, 2)

    coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
    print("{\"op\": \"move\", " + coord_string + "},")

    longitude_angle += math.tau / num_longitude_divisions

    # round to 2 d.p.
    x = round(x, 2)
    y = round(y, 2)
    z = round(z, 2)

    coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
    print("{\"op\": \"move\", " + coord_string + "},")
    # color = colors[ring_index]

r = 0
g = 0
b = 0
color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
print("{\"op\": \"set_color\", " + color_string + "},")
