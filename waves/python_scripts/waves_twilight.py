import math

# Spiral

# Colors
violet = {"r": 15, "g": 0, "b": 40}
purple = {"r": 50, "g": 0, "b": 120}
lilac = {"r": 90, "g": 0, "b": 200}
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

colors = [light_blue, purple, lilac, light_pink, light_blue, purple, lilac, light_pink]



# Parameters
num_divisions = 24
initial_radius = 0.38
amplitude = 0.72
angle = 0
angle_offset = math.tau / 8

horizontal_rate = 0.75

x_initial_offset = -0.9
x_offset = 0
y_initial_offset = 0
y_offset = 0
num_waves = 8

for frame_index in range(6, 24):
    frame_number = frame_index
    angle_animation_offset = frame_number * math.tau / 24

    file_name = r"waves_twilight_frame" + str(frame_number) + ".json"
    file_object = open(file_name, "w")

    file_object.write("{")
    file_object.write("\n")
    file_object.write(f"\"name\": \"Waves Twilight Frame {frame_number}\",")
    file_object.write("\n")
    file_object.write("\"commands\": [")
    file_object.write("\n")

    # Set position
    # Set position
    x = x_offset + x_initial_offset
    y = amplitude * math.sin(angle + angle_animation_offset) + y_initial_offset


    # round to 2 d.p.
    x = round(x, 2)
    y = round(y, 2)
    z = 0

    coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
    file_object.write("{\"op\": \"move\", " + coord_string + "},")
    file_object.write("\n")

    # Create spiral by drawing circles that decrease in radii
    # and increase in y position
    for wave_index in range(num_waves):

        # Set color
        color = colors[wave_index]
        r = color["r"]
        g = color["g"]
        b = color["b"]

        color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
        file_object.write("{\"op\": \"set_color\", " + color_string + "},")
        file_object.write("\n")

        for index in range(0, int(abs(x_initial_offset * 2) / 0.05)):
            # Set position
            x = x_offset + x_initial_offset
            y = amplitude * math.sin(angle + (angle_offset * wave_index) + angle_animation_offset) + y_initial_offset

            # round to 2 d.p.
            x = round(x, 2)
            y = round(y, 2)
            z = 0

            coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
            file_object.write("{\"op\": \"move\", " + coord_string + "},")
            file_object.write("\n")

            x_offset += 0.05
            angle += (math.tau / num_divisions) * horizontal_rate
            #radius -= 0.0026
            #radius = max(radius, 0)
            # y_offset += 0.0075
        r = 0
        g = 0
        b = 0
        color_string = f"\"r\": {r}, \"g\": {g}, \"b\": {b}"
        file_object.write("{\"op\": \"set_color\", " + color_string + "},")
        file_object.write("\n")

        x_offset = 0

        # Set position
        x = x_offset + x_initial_offset
        y = amplitude * math.sin(angle + (angle_offset * wave_index) + angle_animation_offset) + y_initial_offset

        # round to 2 d.p.
        x = round(x, 2)
        y = round(y, 2)
        z = 0

        coord_string = f"\"x\": {x}, \"y\": {y}, \"z\": {z}"
        file_object.write("{\"op\": \"move\", " + coord_string + "},")
        file_object.write("\n")
        # color = colors[ring_index]
    file_object.write("]")
    file_object.write("\n")
    file_object.write("}")
    file_object.write("\n")