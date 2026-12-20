import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

total = 0
for token in data.split():
    value = int(token)
    if not value & 1:
        total += value * value

os.makedirs("/output", exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open("/output/" + out_name, "w") as f:
    f.write(str(total) + "\n")
