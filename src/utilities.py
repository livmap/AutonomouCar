
# Check for collisions with rectangular objects
def collide(x1, y1, w1, h1, x2, y2, w2, h2):

    col = False

    if abs(x2 - x1) < ((w1 + w2)/2):
        if abs(y2 - y1) < ((h1 + h2)/2):
            col = True

    return col
