import struct, zlib, math

class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.buf = bytearray(w * h * 3)
        r, g, b = bg
        for i in range(w * h):
            self.buf[i*3] = r
            self.buf[i*3+1] = g
            self.buf[i*3+2] = b

    def rect(self, x, y, w, h, color):
        r, g, b = color
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for py in range(y0, y1):
            idx = (py * self.w + x0) * 3
            for px in range(x0, x1):
                self.buf[idx] = r
                self.buf[idx+1] = g
                self.buf[idx+2] = b
                idx += 3

    def line(self, x0, y0, x1, y1, color):
        r, g, b = color
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            if 0 <= x0 < self.w and 0 <= y0 < self.h:
                idx = (y0 * self.w + x0) * 3
                self.buf[idx], self.buf[idx+1], self.buf[idx+2] = r, g, b
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color, fill=True):
        cr = color
        r2 = r * r
        y0, y1 = max(0, cy - r), min(self.h - 1, cy + r)
        for py in range(y0, y1 + 1):
            dy2 = (py - cy) ** 2
            rem = r2 - dy2
            if rem < 0: continue
            dx = int(math.isqrt(rem))
            if fill:
                x0, x1 = max(0, cx - dx), min(self.w - 1, cx + dx)
                idx = (py * self.w + x0) * 3
                for px in range(x0, x1 + 1):
                    self.buf[idx], self.buf[idx+1], self.buf[idx+2] = cr[0], cr[1], cr[2]
                    idx += 3
            else:
                for px in (cx - dx, cx + dx):
                    if 0 <= px < self.w:
                        idx = (py * self.w + px) * 3
                        self.buf[idx], self.buf[idx+1], self.buf[idx+2] = cr[0], cr[1], cr[2]

    def poly(self, points, color):
        if not points: return
        r, g, b = color
        min_y = max(0, min(p[1] for p in points))
        max_y = min(self.h - 1, max(p[1] for p in points))
        n = len(points)
        for y in range(min_y, max_y + 1):
            nodes = []
            j = n - 1
            for i in range(n):
                yi, yj = points[i][1], points[j][1]
                xi, xj = points[i][0], points[j][0]
                if (yi < y and yj >= y) or (yj < y and yi >= y):
                    nodes.append(int(xi + (y - yi) / (yj - yi) * (xj - xi)))
                j = i
            nodes.sort()
            for k in range(0, len(nodes), 2):
                if k + 1 < len(nodes):
                    x_start = max(0, nodes[k])
                    x_end = min(self.w - 1, nodes[k+1])
                    idx = (y * self.w + x_start) * 3
                    for px in range(x_start, x_end + 1):
                        self.buf[idx], self.buf[idx+1], self.buf[idx+2] = r, g, b
                        idx += 3

    def burst(self, cx, cy, r, color):
        pts = []
        for i in range(16):
            rad = r if (i % 2 == 0) else (r * 0.45)
            ang = i * math.pi / 8.0
            pts.append((int(cx + rad * math.cos(ang)), int(cy + rad * math.sin(ang))))
        self.poly(pts, color)

def save_png(canvas, path):
    raw = bytearray()
    w, h = canvas.w, canvas.h
    for y in range(h):
        raw.append(0)
        start = y * w * 3
        raw.extend(canvas.buf[start:start + w * 3])
    comp = zlib.compress(bytes(raw), 9)
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
