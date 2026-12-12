import math

# Spiral

# Colors
violet = {"r": 15, "g": 0, "b": 40}
purple = {"r": 50, "g": 0, "b": 120}
lilac = {"r": 90, "g": 0, "b": 200}
light_purple = {"r": 230, "g": 5, "b": 10}
magenta = {"r": 50, "g": 0, "b": 50}
pink = {"r": 120, "g": 0, "b": 1}
light_pink = {"r": 160, "g": 0, "b": 2}
paler_pink = {"r": 230, "g": 5, "b": 10}
red = {"r": 120, "g": 0, "b": 0}
orange = {"r": 90, "g": 1, "b": 0}
yellow = {"r": 90, "g": 7, "b": 0}
lime = {"r": 2, "g": 20, "b": 0}
green = {"r": 0, "g": 25, "b": 0}
teal = {"r": 0, "g": 10, "b": 60}
light_blue = {"r": 0, "g": 2, "b": 128}
indigo = {"r": 10, "g": 0, "b": 90}

pink_transition = []
colors = [light_blue, lilac, light_pink, paler_pink, light_pink, lilac]

# Parameters
num_divisions = 24
initial_radius = 0.38
radius = initial_radius
angle = 0

angle_animation_offset = 0 * math.tau / 30

x_initial_offset = 0.7
x_offset = 0
num_loops = 8
num_spirals = 4

file_name = r"spiral_force_field.json"
file_object = open(file_name, "w")

file_object.write("{")
file_object.write("\n")
file_object.write(f"\"name\": \"Rainbow Spiral\",")
file_object.write("\n")
file_object.write("\"commands\": [")
file_object.write("\n")

# Set position
z = radius * math.cos(angle)
y = radius * math.sin(angle)
x = x_offset + x_initial_offset

x = round(x, 2)
y = round(y, 2)
z = round(z, 2)
coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
file_object.write("{\"op\": \"move\", " + coord_string + "},")
file_object.write("\n")

# Draw rotating circle

# Create spirals by drawing circles that decrease in z position
#for spiral_index in range(num_spirals):
for loop_index in range(num_loops):
    for division_index in range(0, num_divisions):

        # Set color
        color_index = math.floor(division_index / (num_divisions / len(colors) ))
        # file_object.write(division_index, color_index)
        color = colors[color_index]
        r = color["r"]
        g = color["g"]
        b = color["b"]

        color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
        file_object.write("{\"op\": \"set_color\", " + color_string + "},")
        file_object.write("\n")

        # Set position
        z = radius * math.cos(angle)
        y = radius * math.sin(angle)
        x = x_offset + x_initial_offset

        # round to 2 d.p.
        x = round(x, 2)
        y = round(y, 2)
        z = round(z, 2)

        coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
        file_object.write("{\"op\": \"move\", " + coord_string + "},")
        file_object.write("\n")

        angle += math.tau / num_divisions
        # radius -= 0.0026
        # radius = max(radius, 0)
        x_offset -= 0.0075

    # color = colors[ring_index]

r = 0
g = 0
b = 0
color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
file_object.write("{\"op\": \"set_color\", " + color_string + "}")
file_object.write("\n")

# Create shadowy figure ON FFFFFFIIIIIIIRRRRREEEEEEE


file_object.write("]")
file_object.write("\n")
file_object.write("}")
file_object.write("\n")
