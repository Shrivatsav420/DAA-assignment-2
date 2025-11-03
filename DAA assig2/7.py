import math

# Euclidean distance
def dist(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

# Brute force for small sets
def brute(points):
    best = float('inf')
    pair = ()
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = dist(points[i], points[j])
            if d < best:
                best, pair = d, (points[i], points[j])
    return best, pair

# Check strip points near midline
def strip_closest(strip, d_min):
    best = d_min
    pair = ()
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if strip[j][1] - strip[i][1] >= best:
                break
            d = dist(strip[i], strip[j])
            if d < best:
                best, pair = d, (strip[i], strip[j])
    return best, pair

# Recursive divide & conquer
def closest_rec(px, py):
    n = len(px)
    if n <= 3:
        return brute(px)

    mid = n // 2
    mid_x = px[mid][0]
    Lx, Rx = px[:mid], px[mid:]
    Ly = [p for p in py if p[0] <= mid_x]
    Ry = [p for p in py if p[0] > mid_x]

    dL, pL = closest_rec(Lx, Ly)
    dR, pR = closest_rec(Rx, Ry)
    d_min, pair_min = (dL, pL) if dL < dR else (dR, pR)

    strip = [p for p in py if abs(p[0] - mid_x) < d_min]
    d_strip, p_strip = strip_closest(strip, d_min)

    return (d_strip, p_strip) if d_strip < d_min else (d_min, pair_min)

# Wrapper
def closest_pair(points):
    px = sorted(points)
    py = sorted(points, key=lambda p: p[1])
    return closest_rec(px, py)


# Example
points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4), (6, 8)]
d, pair = closest_pair(points)

print("Closest Points:", pair)
print("Minimum Distance:", round(d, 3))
