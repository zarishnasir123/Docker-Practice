# print("Hello from my custom Docker image!")

# name = "Backend Engineer"

# print(f"Welcome, {name}")

# print("Updated application version")

# import requests

# print("Application started")

# response = requests.Response()
# response.status_code = 200

# print("Status code:", response.status_code)

import sys

environment = sys.argv[1]

print(f"Application running in {environment} mode")