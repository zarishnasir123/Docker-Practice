from datetime import datetime
from pathlib import Path

# In the container this is /app/data/visits.txt
data_file = Path("data/visits.txt")
data_file.parent.mkdir(exist_ok=True)

# Add one line for every run
with data_file.open("a") as file:
    file.write(f"Visit at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

visits = data_file.read_text().splitlines()

print(f"Total visits: {len(visits)}")
