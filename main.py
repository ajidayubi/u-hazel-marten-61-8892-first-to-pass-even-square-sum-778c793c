import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

total = sum(value * value for value in map(int, data.split()) if not value & 1)

os.makedirs("/output", exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open("/output/" + out_name, "w") as f:
    f.write(str(total) + "\n")
