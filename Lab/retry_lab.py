
import time

attempt = 0

while attempt < 3:
    attempt += 1
    print(f"Attempt {attempt}")

    if attempt < 3:
        print("Request failed. Retrying in 2 seconds...")
        time.sleep(2)
    else:
        print("Request successful!")
