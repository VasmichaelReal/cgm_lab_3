import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull


FIG_WIDTH_PX = 960
FIG_HEIGHT_PX = 540
FIG_DPI = 300

fig_width_in = FIG_WIDTH_PX / FIG_DPI
fig_height_in = FIG_HEIGHT_PX / FIG_DPI

fig, ax = plt.subplots(figsize=(fig_width_in, fig_height_in), dpi=FIG_DPI)

points = []
dataset_filename = 'DS8.txt'

try:
    with open(dataset_filename, 'r') as f:
        for line in f:
            parts = line.strip().split()

            if len(parts) == 2:
                points.append([int(parts[0]), int(parts[1])])

except FileNotFoundError:
    print(f"ERROR: file '{dataset_filename}' is not found!")
    exit()

if len(points) < 3:
    print("Not enough points to generate Convex Hull")
    exit()

hull = ConvexHull(points)

hull_filename = 'convex_hull.txt'
try:
    with open(hull_filename, 'w') as f:
        for vertex in hull.vertices:
            p = points[vertex]
            f.write(f"{p[0]} {p[1]}\n")
except Exception as e:
    print(f"Error saving hull dataset: {e}")

x_coordinates = [p[0] for p in points]
y_coordinates = [p[1] for p in points]

ax.scatter(x_coordinates, y_coordinates, s=1, color='black')

for simplex in hull.simplices:
    p1 = points[simplex[0]]
    p2 = points[simplex[1]]
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], 'b-')

ax.set_xlim(0, FIG_WIDTH_PX)
ax.set_ylim(0, FIG_HEIGHT_PX)

output_filename = 'hull_plot.png'

try:
    fig.savefig(output_filename)
    print(f"Plot saved to '{output_filename}'")
except Exception as e:
    print(f"Cannot save the file. Error: {e}")