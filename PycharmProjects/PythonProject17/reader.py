import sys
import os
import csv

# Step 1: Check minimum arguments
if len(sys.argv) < 3:
    print("Usage: python reader.py <src> <dst> <change1> <change2> ...")
    sys.exit(1)

src = sys.argv[1]
dst = sys.argv[2]
changes = sys.argv[3:]

# Step 2: Check if source file exists
if not os.path.isfile(src):
    print(f"Error: '{src}' is not a valid file.")
    directory = os.path.dirname(src) or "."
    print("Files in the directory:")
    for filename in os.listdir(directory):
        print(" -", filename)
    sys.exit(1)

# Step 3: Read CSV file
try:
    with open(src, newline="") as f:
        reader = csv.reader(f)
        data = list(reader)
except Exception as e:
    print("Error reading CSV file:", e)
    sys.exit(1)

# Step 4: Apply changes
for change in changes:
    try:
        x, y, value = change.split(",", 2)
        x = int(x)
        y = int(y)

        if y < 0 or y >= len(data):
            print(f"Skipping change '{change}': row out of range")
            continue

        if x < 0 or x >= len(data[y]):
            print(f"Skipping change '{change}': column out of range")
            continue

        data[y][x] = value

    except ValueError:
        print(f"Skipping invalid change format: '{change}'")

# Step 5: Display modified CSV
print("\nModified CSV content:")
for row in data:
    print(",".join(row))

# Step 6: Save to destination file
try:
    with open(dst, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)
except Exception as e:
    print("Error writing CSV file:", e)
    sys.exit(1)
