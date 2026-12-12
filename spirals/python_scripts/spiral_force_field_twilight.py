import math

# Spiral

# Colors
violet = {"r": 15, "g": 0, "b": 40}
purple = {"r": 50, "g": 0, "b": 120}
lilac = {"r": 90, "g": 0, "b": 200}
magenta = {"r": 50, "g": 0, "b": 50}
pink = {"r": 120, "g": 0, "b": 1}
light_pink = {"r": 160, "g": 0, "b": 2}
paler_pink = {"r": 200, "g": 0, "b": 3}
red = {"r": 120, "g": 0, "b": 0}
orange = {"r": 90, "g": 1, "b": 0}
yellow = {"r": 90, "g": 7, "b": 0}
lime = {"r": 2, "g": 20, "b": 0}
green = {"r": 0, "g": 25, "b": 0}
teal = {"r": 0, "g": 10, "b": 60}
light_blue = {"r": 0, "g": 2, "b": 128}
indigo = {"r": 10, "g": 0, "b": 90}

pink_transition = []
colors = [light_blue, lilac, light_pink, paler_pink]

# Parameters
num_divisions = 24
initial_radius = 0.38
radius = initial_radius
angle = 0

angle_animation_offset = 0 * math.tau / 30

z_initial_offset = 0.7
z_offset = 0
num_loops = 3
num_spirals = 4

# Set position
x = radius * math.cos(angle)
y = radius * math.sin(angle)
z = z_offset + z_initial_offset

x = round(x, 2)
y = round(y, 2)
z = round(z, 2)
coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
print("{\"op\": \"move\", " + coord_string + "},")

# Draw rotating circle

# Create spirals by drawing circles that decrease in z position
for spiral_index in range(num_spirals):
    for loop_index in range(num_loops):
        for division_index in range(0, num_divisions):

            # Set color
            color_index = math.floor(division_index / (num_divisions / len(colors) ))
            # print(division_index, color_index)
            color = colors[color_index]
            r = color["r"]
            g = color["g"]
            b = color["b"]

            # first semi circle is blank
            if not(ring_index == 0 and division_index < num_divisions/2):
                color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
                print("{\"op\": \"set_color\", " + color_string + "},")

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
                print("{\"op\": \"move\", " + coord_string + "},")

            angle += math.tau / num_divisions
            radius -= 0.0026
            radius = max(radius, 0)
            y_offset += 0.0075

        # color = colors[ring_index]

r = 0
g = 0
b = 0
color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
print("{\"op\": \"set_color\", " + color_string + "},")

# Create shadowy figure ON FFFFFFIIIIIIIRRRRREEEEEEE



