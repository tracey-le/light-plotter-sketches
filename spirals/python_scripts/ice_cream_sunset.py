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
num_divisions = 24
initial_radius = 0.38
radius = initial_radius
angle = 0
angle_animation_offset = 0

y_initial_offset = -0.1
y_offset = 0
num_rings = 5

file_name = r"ice_cream_sunset.json"
file_object = open(file_name, "w")

file_object.write("{")
file_object.write("\n")
file_object.write(f"\"name\": \"Ice Cream Sunset\",")
file_object.write("\n")
file_object.write("\"commands\": [")
file_object.write("\n")

# Set position
x = radius * math.cos(angle)
z = radius * math.sin(angle)
y = y_offset + y_initial_offset

x = round(x, 2)
y = round(y, 2)
z = round(z, 2)
coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
file_object.write("{\"op\": \"move\", " + coord_string + "},")
file_object.write("\n")

# Create spiral by drawing circles that decrease in radii
# and increase in y position
for ring_index in range(num_rings):
    for division_index in range(0, num_divisions):

        # Set color
        color_index = math.floor(division_index / (num_divisions / len(colors) ))
        # file_object.write(division_index, color_index)
        color = colors[color_index]
        r = color["r"]
        g = color["g"]
        b = color["b"]

        # first semi circle is blank
        if not(ring_index == 0 and division_index < num_divisions/2):
            color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
            file_object.write("{\"op\": \"set_color\", " + color_string + "},")
            file_object.write("\n")

        # Set position
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        y = y_offset + y_initial_offset

        # round to 2 d.p.
        x = round(x, 2)
        y = round(y, 2)
        z = round(z, 2)

        # first semi circle is blank
        # last move command is so that the LED is in correct position
        if not (ring_index == 0 and division_index < num_divisions / 2 - 1):
            coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
            file_object.write("{\"op\": \"move\", " + coord_string + "},")
            file_object.write("\n")

        angle += math.tau / num_divisions
        radius -= 0.0026
        radius = max(radius, 0)
        y_offset += 0.0075

    # color = colors[ring_index]

r = 0
g = 0
b = 0
color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
file_object.write("{\"op\": \"set_color\", " + color_string + "},")
file_object.write("\n")

# Create white waffle cone
waffle_cone_radius = initial_radius - 0.08
num_waffle_cone_tiers = 4
waffle_cone_y_offset = y_initial_offset - 0.06

waffle_cone_side_positions = []

# Set position
x = waffle_cone_radius * math.cos(angle)
z = waffle_cone_radius * math.sin(angle)
y = waffle_cone_y_offset

# round to 2 d.p.
x = round(x, 2)
y = round(y, 2)
z = round(z, 2)

coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
file_object.write("{\"op\": \"move\", " + coord_string + "},")
file_object.write("\n")

for tier_index in range(num_waffle_cone_tiers):
    for division_index in range(0, num_divisions):
        r = 255
        g = 15
        b = 20

        color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
        file_object.write("{\"op\": \"set_color\", " + color_string + "},")
        file_object.write("\n")

        # Set position
        x = waffle_cone_radius * math.cos(angle)
        z = waffle_cone_radius * math.sin(angle)
        y = waffle_cone_y_offset

        # round to 2 d.p.
        x = round(x, 2)
        y = round(y, 2)
        z = round(z, 2)

        coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
        file_object.write("{\"op\": \"move\", " + coord_string + "},")
        file_object.write("\n")

        if division_index == num_divisions / 2:
            waffle_cone_side_positions.append(coord_string)

        angle += math.tau / num_divisions
    waffle_cone_radius -= 0.08
    waffle_cone_radius = max(waffle_cone_radius, 0.02)
    waffle_cone_y_offset -= 0.15


r = 0
g = 0
b = 0
color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
file_object.write("{\"op\": \"set_color\", " + color_string + "}")
file_object.write("\n")
#
# # Draw waffle cone other side
# for coord_string in waffle_cone_side_positions:
#     file_object.write("{\"op\": \"move\", " + coord_string + "},")
#     r = 120
#     g = 120
#     b = 120
#     color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
#     file_object.write("{\"op\": \"set_color\", " + color_string + "},")

file_object.write("]")
file_object.write("\n")
file_object.write("}")
file_object.write("\n")
